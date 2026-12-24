"""The production line: starts the next lesson by itself.   python3 course_queue.py   (needs gh)
queue.json lists the checked episodes in order. When no course render is busy, everything of the next lesson that is not uploaded yet
(the long lesson first, its reels right after it) is started in one run. Something that failed twice in 18 hours waits for a person."""
import datetime as dt, json, os, pathlib, subprocess, time
H = pathlib.Path(__file__).parent; ST = json.loads((H / "../../state/course_uploads.json").read_text()); REPO = f"repos/{os.environ['GITHUB_REPOSITORY']}"
api = lambda *a: subprocess.run(["gh", "api", *a], capture_output=True, text=True, check=True).stdout
Q = json.loads((H / "queue.json").read_text()); UP = {k: v for k, v in ST.items() if not v.get("redo")} | (json.loads(W.read_text()) if (W := H / "../../state/course_waiting.json").exists() else {})  # finished videos that only wait for their upload count as made; "redo": made again, the old copy stays private


def retry(runs, uploads, queue):
    """a run that failed once: only its failed parts are made again, never the whole video"""
    r = runs[0] if runs else None
    if r and r["status"] == "completed" and r["conclusion"] == "failure" and r.get("run_attempt", 1) == 1 and any(e in queue and e not in uploads for e in r["display_title"].removeprefix("course ").split(",")): return r["id"]


def pick(queue, uploads, runs, now):
    """the episodes to start now, or [] with the reason"""
    if any(r["status"] != "completed" for r in runs): return [], "a render is still busy"
    lim = (now - dt.timedelta(hours=18)).strftime("%Y-%m-%dT%H:%M:%SZ"); fails = {}
    for r in runs:
        if r["conclusion"] == "failure" and r["created_at"] > lim:
            for e in r["display_title"].removeprefix("course ").split(","): fails[e] = fails.get(e, 0) + r.get("run_attempt", 1)
    for lesson in dict.fromkeys(e.split("_")[0] for e in queue):
        todo = [e for e in queue if e.split("_")[0] == lesson and e not in uploads]
        for e in todo:
            if fails.get(e, 0) >= 2: print(f"::error::{e} failed twice, somebody has to look at it")
        todo = [e for e in todo if fails.get(e, 0) < 2]
        if todo: return todo, f"start {lesson}"
    return [], "everything in the queue is uploaded"


def group(todo, st):
    """corrected episodes ("redo": "<run number>") go alone: that run's voice and parts are kept, only the changed pictures are drawn. -> (episodes, run)"""
    run = lambda e: r if isinstance(r := st.get(e, {}).get("redo"), str) else ""
    return [e for e in todo if run(e) == run(todo[0])], run(todo[0])


if __name__ == "__main__":
    for _ in range(30 if os.environ.get("AFTER") else 0):  # the render that called us needs a few seconds to end
        if json.loads(api(f"{REPO}/actions/runs/{int(os.environ['AFTER'])}"))["status"] == "completed": break
        time.sleep(8)
    runs = json.loads(api(f"{REPO}/actions/workflows/course.yml/runs?per_page=50"))["workflow_runs"]
    if again := retry(runs, UP, Q): print("only the failed parts again:", again); api("-X", "POST", f"{REPO}/actions/runs/{again}/rerun-failed-jobs"); raise SystemExit
    todo, why = pick(Q, UP, runs, dt.datetime.now(dt.timezone.utc)); print(why, todo)
    todo, old = group(todo, ST) if todo else ([], "")
    if todo: api("-X", "POST", f"{REPO}/actions/workflows/course.yml/dispatches", "-f", "ref=main", "-f", f"inputs[eps]={','.join(todo)}", "-f", "inputs[upload]=yes", "-f", f"inputs[reuse]={old}")
