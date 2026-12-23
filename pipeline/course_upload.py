"""Upload one finished lesson or reel PRIVATE for the owner's review, and add it to its (private) playlist.
  python -m pipeline.course_upload <ep> <video.mp4> [thumb.jpg] [run id]
state/course_uploads.json remembers every upload, so an episode is never uploaded twice by mistake (FORCE=1 to allow)."""
import json, os, sys
from pathlib import Path

STATE = Path("state/course_uploads.json")


def private_playlist(yt, title: str, video_id: str) -> None:
    pid, page = None, None
    while not pid:
        r = yt.playlists().list(part="snippet", mine=True, maxResults=50, pageToken=page).execute()
        pid = next((p["id"] for p in r.get("items", []) if p["snippet"]["title"] == title), None); page = r.get("nextPageToken")
        if not page: break
    if not pid:
        pid = yt.playlists().insert(part="snippet,status", body={"snippet": {"title": title, "description": "Watch in order. Every video builds on the last one."}, "status": {"privacyStatus": "private"}}).execute()["id"]
    yt.playlistItems().insert(part="snippet", body={"snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": video_id}}}).execute()


def main(ep: str, video: Path, thumb: Path | None = None, run: str = "") -> None:
    from pipeline import youtube_upload as yt
    done = json.loads(STATE.read_text()) if STATE.exists() else {}
    if ep in done and not done[ep].get("redo") and not os.getenv("FORCE"):
        print(f"{ep} is already uploaded: https://youtu.be/{done[ep]['id']}"); return
    meta = dict(json.loads(Path(f"studio/course/episodes/{ep}.json").read_text())["yt"]); playlist = meta.pop("playlist", None); meta.pop("thumb", None)
    os.environ["YT_PRIVACY"] = "private"
    vid = yt.upload(video, thumb, meta)
    old = done.get(ep, {}); done[ep] = {"id": vid, "title": meta["title"], "privacy": "private", "run": run, **({"old": old.get("old", []) + [old["id"]]} if old else {})}  # "run" holds the file for Instagram
    STATE.write_text(json.dumps(done, indent=1))
    print(f"PRIVATE https://youtu.be/{vid}  {meta['title']}")
    if playlist:
        try: private_playlist(yt._client(), playlist, vid)
        except Exception as e: print(f"::warning::playlist not updated: {e}")


if __name__ == "__main__":
    main(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]) if len(sys.argv) > 3 else None, sys.argv[4] if len(sys.argv) > 4 else "")
