"""Makes the checked course videos public, a few every day: YouTube (long lessons and Shorts) and Instagram and Facebook (Reels).
  python -m pipeline.course_publish [--dry]        (runs every hour, course_publish.yml)

THE LOCK: nothing happens while "approved" in state/course_publish.json is empty. Only the owner's yes puts something in it:
  "approved": ["lx01", "lx02"]   these lessons with their reels        "approved": ["all"]   every uploaded lesson, in order
A video goes public only when its check was good (state/course_checked.json, written by course_check.yml after each render).
Order: long lessons in the order of queue.json; a reel never comes before its long lesson. A missed hour is made up in the next one."""
import datetime as dt, json, os, subprocess, sys
from pathlib import Path

IST = dt.timezone(dt.timedelta(hours=5, minutes=30)); STATE = Path("state/course_publish.json"); UPLOADS = Path("state/course_uploads.json"); CHECKED = Path("state/course_checked.json"); QUEUE = Path("studio/course/queue.json")
is_reel = lambda ep: ep.split("_")[1][0] == "r" and ep.split("_")[1][1:].isdigit()


def due(state: dict, uploads: dict, queue: list, now: dt.datetime, checked: dict) -> list:
    """the videos to publish in this hour: at most one long lesson and one reel"""
    ready = lambda e: e in uploads and not uploads[e].get("redo") and checked.get(e, {}).get("ok") and checked[e]["run"] == uploads[e]["run"]  # uploaded, and exactly this copy passed the check
    ok, live, today = state["approved"], state["live"], now.strftime("%Y-%m-%d"); out = []
    for kind, times in (("long", state["long_times"]), ("reel", state["reel_times"])):
        slots = sum(t <= now.strftime("%H:%M") for t in times)
        used = sum(v["at"][:10] == today and is_reel(e) == (kind == "reel") for e, v in live.items())
        if used >= slots: continue
        for ep in queue:
            les = ep.split("_")[0]
            if is_reel(ep) != (kind == "reel") or ep in live or not ("all" in ok or les in ok): continue
            if kind == "long":
                if ready(ep): out.append(ep)
                break  # lessons stay in order: never jump over one that is not ready
            if not any(e.split("_")[0] == les and not is_reel(e) for e in live): break
            if not ready(ep): continue
            out.append(ep); break
    return out


def public(yt, vid: str) -> None:
    it = yt.videos().list(part="status", id=vid).execute()["items"][0]; st = {k: v for k, v in it["status"].items() if k in ("license", "embeddable", "publicStatsViewable", "selfDeclaredMadeForKids", "containsSyntheticMedia")}
    yt.videos().update(part="status", body={"id": vid, "status": {**st, "privacyStatus": "public"}}).execute()


def playlist_public(yt, title: str, state: dict) -> None:
    if title in state.setdefault("playlists", []): return
    r = yt.playlists().list(part="snippet,status", mine=True, maxResults=50).execute()
    for p in r.get("items", []):
        if p["snippet"]["title"] == title:
            yt.playlists().update(part="snippet,status", body={"id": p["id"], "snippet": {"title": title, "description": p["snippet"].get("description", "")}, "status": {"privacyStatus": "public"}}).execute(); state["playlists"].append(title)


def video(ep: str, up: dict) -> Path:
    d = Path("ig") / ep; d.mkdir(parents=True, exist_ok=True); f = d / f"{ep}.mp4"
    if not f.exists(): subprocess.run(["gh", "run", "download", up["run"], "-n", f"video-{ep}", "-D", str(d)], check=True)
    return f


def words(meta: dict) -> tuple[str, str]:
    title = meta["title"].replace(" #shorts", ""); tags = " ".join("#" + t.replace(" ", "").replace("-", "") for t in meta.get("tags", [])[:6])
    return title, f"{title}\n\n{tags} #reels"


def instagram(ep: str, up: dict, meta: dict) -> str:
    from pipeline import social
    with social._PublicLink(social._ig_ready(video(ep, up))) as url:
        return social._instagram(url, words(meta)[1])


def facebook(todo: list, state: dict, uploads: dict, save) -> None:
    """every reel that is public goes to the Facebook page too: the new ones, and one older one that is not there yet (3 tries)"""
    from pipeline import facebook as fb, social
    if not fb.enabled(): print("::warning::no Facebook page keys"); return
    old = [e for e, v in state["live"].items() if is_reel(e) and not v.get("fb") and v.get("fb_tries", 0) < 3 and e not in todo][:1]
    for ep in [e for e in todo if is_reel(e)] + old:
        rec = state["live"][ep]
        try:
            title, text = words(json.loads(Path(f"studio/course/episodes/{ep}.json").read_text())["yt"])
            print("Facebook:", ep, fb.post(social._ig_ready(video(ep, uploads[ep])), title, text, rec, save))
        except Exception as e:
            rec["fb_tries"] = rec.get("fb_tries", 0) + 1; save(); print(f"::warning::Facebook failed for {ep} (try {rec['fb_tries']}): {str(e)[:400]}")


def main(dry: bool) -> None:
    state, uploads, queue, checked = (json.loads(p.read_text()) for p in (STATE, UPLOADS, QUEUE, CHECKED)); now = dt.datetime.now(IST)
    if not state["approved"]: print("LOCKED: the owner has not said yes yet, nothing is published"); return
    todo = due(state, uploads, queue, now, checked); print("now:", todo or "nothing is due")
    # Instagram again for reels where it failed before (3 tries)
    again = [e for e, v in state["live"].items() if is_reel(e) and not v.get("ig") and v.get("tries", 0) < 3 and e not in todo][:1]
    if dry: print("Instagram again:", again); return
    from pipeline import social, youtube_upload
    yt = youtube_upload._client(); save = lambda: STATE.write_text(json.dumps(state, indent=1))
    for ep in todo:
        meta = json.loads(Path(f"studio/course/episodes/{ep}.json").read_text())["yt"]
        public(yt, uploads[ep]["id"]); state["live"][ep] = {"at": now.isoformat(timespec="minutes"), "id": uploads[ep]["id"]}; save()
        print(f"PUBLIC https://youtu.be/{uploads[ep]['id']}  {meta['title']}")
        if meta.get("playlist"):
            try: playlist_public(yt, meta["playlist"], state); save()
            except Exception as e: print(f"::warning::playlist: {e}")
    for ep in [e for e in todo if is_reel(e)] + again:
        rec = state["live"][ep]
        if not social._enabled(): print("::warning::no Instagram keys"); break
        try:
            rec["ig"] = instagram(ep, uploads[ep], json.loads(Path(f"studio/course/episodes/{ep}.json").read_text())["yt"]); print("Instagram:", ep, rec["ig"])
        except Exception as e:
            rec["tries"] = rec.get("tries", 0) + 1; print(f"::warning::Instagram failed for {ep} (try {rec['tries']}): {str(e)[:400]}")
        save()
    facebook(todo, state, uploads, save)


if __name__ == "__main__":
    main("--dry" in sys.argv)
