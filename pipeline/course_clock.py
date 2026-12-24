"""The clock of the course: starts the publisher at the times of state/course_publish.json (IST).
GitHub starts timed jobs hours late or not at all, so this job waits by itself (course_clock.yml) and is followed by a new one.
Starting the publisher too often is harmless: it only publishes what is due, and never the same video twice."""
import datetime as dt, json, os, subprocess, sys, time
from pathlib import Path

IST = dt.timezone(dt.timedelta(hours=5, minutes=30)); STATE = Path("state/course_publish.json"); AGAIN = (1, 25, 50)  # minutes after a posting time: start, and two checks


def starts(state: dict, a: dt.datetime, b: dt.datetime) -> list:
    """all moments between a and b (a excluded) when the publisher is started"""
    out = []
    for d in range(-1, 2):
        day = (a.astimezone(IST) + dt.timedelta(days=d)).date()
        for t in state["long_times"] + state["reel_times"]:
            h, m = map(int, t.split(":")); s = dt.datetime(day.year, day.month, day.day, h, m, tzinfo=IST)
            out += [x for k in AGAIN if a < (x := s + dt.timedelta(minutes=k)) <= b]
    return sorted(set(out))


def go(workflow: str, *inputs: str) -> None:
    for i in range(4):
        r = subprocess.run(["gh", "api", "-X", "POST", f"repos/{os.environ['GITHUB_REPOSITORY']}/actions/workflows/{workflow}/dispatches", "-f", "ref=main", *[x for p in inputs for x in ("-f", f"inputs[{p.split('=')[0]}]={p.split('=')[1]}")]])
        if not r.returncode: return
        time.sleep(10 * (i + 1))
    print(f"::warning::could not start {workflow}")


def main(minutes: int) -> None:
    now = lambda: dt.datetime.now(IST); end = now() + dt.timedelta(minutes=minutes); go("course_publish.yml", "dry=no"); last = now(); print("the clock runs until", end.strftime("%H:%M"), flush=True)
    while now() < end:
        time.sleep(30)
        if now().minute % 10 == 0:  # changed times
            try: subprocess.run(["git", "pull", "-q", "--rebase"], timeout=60)
            except subprocess.TimeoutExpired: pass
        n = now()
        if starts(json.loads(STATE.read_text()), last, n): print(n.strftime("%d %H:%M"), "publisher", flush=True); go("course_publish.yml", "dry=no")
        if last.hour != n.hour and json.loads(Path("state/course_waiting.json").read_text()): go("course_waiting.yml")
        last = n


if __name__ == "__main__":
    main(int(sys.argv[1]))
