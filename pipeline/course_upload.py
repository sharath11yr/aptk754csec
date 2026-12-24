"""Upload one finished lesson or reel PRIVATE for the owner's review, and add it to its (private) playlist.
  python -m pipeline.course_upload <ep> <video.mp4> [thumb.jpg] [run id]
  python -m pipeline.course_upload --waiting        upload finished videos that had to wait
state/course_uploads.json remembers every upload, so an episode is never uploaded twice by mistake (FORCE=1 to allow).
YouTube allows only about 100 uploads a day. A finished video over our limit is noted in state/course_waiting.json (episode -> render run)
and goes up later from its saved file. It is never rendered again for that."""
import datetime as dt, json, os, subprocess, sys, time
from pathlib import Path

STATE, WAIT = Path("state/course_uploads.json"), Path("state/course_waiting.json")
CAP = 70  # uploads per YouTube day (it starts at 08:00 UTC); the rest of the daily budget is for publishing and playlists
NOW = lambda: dt.datetime.now(dt.timezone.utc)
load = lambda p: json.loads(p.read_text()) if p.exists() else {}


def full(done: dict, now: dt.datetime) -> bool:
    day = (now - dt.timedelta(hours=8)).strftime("%Y-%m-%d")
    return sum((dt.datetime.fromisoformat(v["at"]) - dt.timedelta(hours=8)).strftime("%Y-%m-%d") == day for v in done.values() if v.get("at")) >= CAP


def is_limit(e: Exception) -> bool:
    return any(w in str(e) for w in ("quotaExceeded", "uploadLimitExceeded", "rateLimitExceeded", "exceeded the number of videos", "exceeded your"))


def save(change, words: str) -> None:
    """change(done, waiting) on the newest state of main, then commit and push at once: two jobs at the same time can't lose an upload"""
    git = lambda *a: subprocess.run(["git", *a], check=True)
    if not os.getenv("GITHUB_ACTIONS"): done, wait = load(STATE), load(WAIT); change(done, wait); STATE.write_text(json.dumps(done, indent=1)); WAIT.write_text(json.dumps(wait, indent=1)); return
    git("config", "user.name", "github-actions[bot]"); git("config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com")
    for i in range(8):
        try:
            git("fetch", "-q", "origin", "main"); git("reset", "-q", "--soft", "origin/main"); git("reset", "-q"); git("checkout", "-q", "origin/main", "--", "state")
            done, wait = load(STATE), load(WAIT); change(done, wait)
            STATE.write_text(json.dumps(done, indent=1)); WAIT.write_text(json.dumps(wait, indent=1))
            git("add", str(STATE), str(WAIT)); git("commit", "-qm", f"Course: {words} [skip ci]"); git("push", "-q", "origin", "HEAD:main"); return
        except subprocess.CalledProcessError: time.sleep(3 + i * 4)
    raise SystemExit(f"could not save the state: {words}")


def private_playlist(yt, title: str, video_id: str) -> None:
    pid, page = None, None
    while not pid:
        r = yt.playlists().list(part="snippet", mine=True, maxResults=50, pageToken=page).execute()
        pid = next((p["id"] for p in r.get("items", []) if p["snippet"]["title"] == title), None); page = r.get("nextPageToken")
        if not page: break
    if not pid:
        pid = yt.playlists().insert(part="snippet,status", body={"snippet": {"title": title, "description": "Watch in order. Every video builds on the last one."}, "status": {"privacyStatus": "private"}}).execute()["id"]
    yt.playlistItems().insert(part="snippet", body={"snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": video_id}}}).execute()


def main(ep: str, video: Path, thumb: Path | None = None, run: str = "") -> bool:
    """True when it is uploaded, False when it has to wait"""
    from pipeline import youtube_upload as yt
    done = load(STATE)
    if ep in done and not done[ep].get("redo") and not os.getenv("FORCE"):
        print(f"{ep} is already uploaded: https://youtu.be/{done[ep]['id']}"); return True
    meta = dict(json.loads(Path(f"studio/course/episodes/{ep}.json").read_text())["yt"]); playlist = meta.pop("playlist", None); meta.pop("thumb", None)
    os.environ["YT_PRIVACY"] = "private"
    try:
        if full(done, NOW()): raise RuntimeError("quotaExceeded: our own daily limit")
        vid = yt.upload(video, thumb, meta)
    except Exception as e:
        if not is_limit(e): raise
        print(f"::warning::{ep} is finished and waits for the next YouTube day ({str(e)[:120]})")
        if ep not in load(WAIT): save(lambda d, w: w.update({ep: run}), f"{ep} is finished, waits for its upload")
        return False

    def change(d, w):
        old = d.get(ep, {}); w.pop(ep, None)
        d[ep] = {"id": vid, "title": meta["title"], "privacy": "private", "run": run, "at": NOW().isoformat(timespec="seconds"), **({"old": old.get("old", []) + [old["id"]]} if old else {})}  # "run" holds the file for Instagram
    print(f"PRIVATE https://youtu.be/{vid}  {meta['title']}")
    save(change, f"{ep} uploaded private")
    if playlist:
        try: private_playlist(yt._client(), playlist, vid)
        except Exception as e: print(f"::warning::playlist not updated: {e}")
    return True


def waiting() -> None:
    for ep, run in load(WAIT).items():
        if full(load(STATE), NOW()): print("the limit of today is reached"); return
        d = Path("/tmp/wait") / ep; subprocess.run(["gh", "run", "download", run, "-n", f"video-{ep}", "-D", str(d)], check=True)
        if not main(ep, d / f"{ep}.mp4", d / "thumb.jpg", run): return


if __name__ == "__main__":
    if sys.argv[1] == "--waiting": waiting()
    else: main(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]) if len(sys.argv) > 3 else None, sys.argv[4] if len(sys.argv) > 4 else "")
