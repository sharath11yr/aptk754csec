"""Old Cyber videos: list, or delete (owner's written request, 23 December 2026).
Only ids in the old upload logs (state/cyber_feed.json, state/history.json) or in the list the owner approved
(state/old_unlisted.json, 115 videos) can be deleted. New course videos never.
  MODE=list | shorts | all   python tools/old_videos.py"""
import json, os, sys
from pathlib import Path
sys.path.insert(0, ".")
from pipeline.youtube_upload import _client
mode = os.getenv("MODE", "list"); J = lambda p: json.loads(Path(p).read_text()) if Path(p).exists() else {}
feed = J("state/cyber_feed.json"); shorts = {v["id"] for k in ("done", "samples") for v in feed.get(k, {}).values()}
longs = {h["youtube_id"] for h in J("state/history.json") if h.get("youtube_id")}; new = {v["id"] for v in J("state/course_uploads.json").values()}
extra = {v["id"] for v in J("state/old_unlisted.json") or []}
yt = _client(); up = yt.channels().list(part="contentDetails,snippet", mine=True).execute()["items"][0]; print("CHANNEL", up["snippet"]["title"])
ids, tok = [], None
while True:
    r = yt.playlistItems().list(part="contentDetails", playlistId=up["contentDetails"]["relatedPlaylists"]["uploads"], maxResults=50, pageToken=tok).execute()
    ids += [i["contentDetails"]["videoId"] for i in r["items"]]; tok = r.get("nextPageToken")
    if not tok: break
rows = []
for i in range(0, len(ids), 50): rows += yt.videos().list(part="snippet,status,statistics,contentDetails", id=",".join(ids[i:i + 50])).execute()["items"]
kind = lambda v: "new" if v in new else "old-short" if v in shorts else "old-long" if v in longs else "old-unlisted" if v in extra else "NOT-IN-LOG"
for v in rows: print("\t".join([kind(v["id"]), v["id"], v["snippet"]["publishedAt"][:10], v["status"]["privacyStatus"], v["status"].get("publishAt", "-")[:16], v["contentDetails"].get("duration", "-"), v["statistics"].get("viewCount", "0"), v["snippet"]["title"][:80]]))
want = {"shorts": {"old-short"}, "all": {"old-short", "old-long", "old-unlisted"}}.get(mode, set()); log = Path("state/deleted_videos.json"); gone = J(log) or []
for v in rows:
    if kind(v["id"]) not in want or v["id"] in new: continue
    try: yt.videos().delete(id=v["id"]).execute()
    except Exception as e: print("STOPPED at", v["id"], str(e)[:200]); break
    gone.append({"id": v["id"], "title": v["snippet"]["title"], "published": v["snippet"]["publishedAt"], "views": v["statistics"].get("viewCount", "0")}); log.write_text(json.dumps(gone, indent=1, ensure_ascii=False)); print("DELETED", v["id"])
print("on channel:", len(rows), {k: sum(kind(v["id"]) == k for v in rows) for k in ("old-short", "old-long", "old-unlisted", "new", "NOT-IN-LOG")}, "deleted so far:", len(gone))
