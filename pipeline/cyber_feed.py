"""Cybersecurity Shorts feed: 2 new vertical Shorts a day from state/cyber_feed_queue.json (pre-written scripts).
Each Short is rendered fresh by the CyberShort composition in studio/shorts (9:16, its own script and
animation); nothing is cut from the long videos.

  python -m pipeline.cyber_feed next N              JSON list of the next N ids not yet uploaded
  python -m pipeline.cyber_feed sample N            JSON list of N varied ids for owner review (first unused per subject)
  python -m pipeline.cyber_feed make ID out.json    writes the episode JSON for the renderer
  python -m pipeline.cyber_feed upload ID ep.json video.mp4 [--private]
        public: scheduled at the next free CYBER_SHORT_TIMES slot (IST); --private: sample for review,
        recorded under "samples" so the real feed still publishes it later.
  python -m pipeline.cyber_feed reels               posts to Instagram every Short whose YouTube time has come
state/cyber_feed.json remembers every upload, so nothing repeats."""
import datetime as dt, json, os, sys
from pathlib import Path

QUEUE = Path("state/cyber_feed_queue.json"); STATE = Path("state/cyber_feed.json")
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))


def load():
    return json.loads(STATE.read_text()) if STATE.exists() else {"done": {}, "samples": {}, "last_slot": None}


def queue():
    return json.loads(QUEUE.read_text())


def slot(state) -> dt.datetime:
    times = [tuple(map(int, t.split(":"))) for t in (os.getenv("CYBER_SHORT_TIMES") or "10:00,19:00").split(",")]
    after = dt.datetime.now(IST) + dt.timedelta(minutes=30)
    if state.get("last_slot"):
        after = max(after, dt.datetime.fromisoformat(state["last_slot"]) + dt.timedelta(minutes=1))
    day = after.date()
    while True:
        for hh, mm in times:
            s = dt.datetime.combine(day, dt.time(hh, mm), IST)
            if s >= after:
                return s
        day += dt.timedelta(days=1)


def upload(key: str, ep_path: Path, video: Path, private: bool) -> None:
    from pipeline import youtube_upload as yt
    state = load(); ep = json.loads(ep_path.read_text()); meta = dict(ep["yt"])
    if private:
        os.environ["YT_PRIVACY"] = "private"
        vid = yt.upload(video, None, meta)
        state.setdefault("samples", {})[key] = {"id": vid, "at": dt.datetime.now(IST).isoformat()}
        print(f"PRIVATE sample https://youtu.be/{vid}  {meta['title']}")
    else:
        os.environ["YT_PRIVACY"] = "public"
        when = slot(state)
        vid = yt.upload(video, None, meta, publish_at=when)
        state["done"][key] = {"id": vid, "publish": when.isoformat()}; state["last_slot"] = when.isoformat()
        print(f"https://youtu.be/{vid} public at {when:%Y-%m-%d %H:%M} IST  {meta['title']}")
    STATE.write_text(json.dumps(state, indent=1))


def reels() -> None:
    """Instagram cannot schedule: post each Short as a Reel once its YouTube publish time has passed.
    The MP4 comes from the release cyber-shorts. Any error is printed and retried next run."""
    import subprocess
    from pipeline import social
    if not social._enabled():
        print("No Instagram secrets - skipping Reels"); return
    state = load(); now = dt.datetime.now(IST); q = {x["id"]: x for x in queue()}
    posted, limit = 0, int(os.getenv("REELS_PER_RUN", "2"))  # don't flood Instagram with the backlog
    for key, rec in state["done"].items():
        if posted >= limit:
            break
        if rec.get("ig") or dt.datetime.fromisoformat(rec["publish"]) > now + dt.timedelta(minutes=5):
            continue
        posted += 1  # count every attempt, so one run never blocks for hours
        print(f"Reel {key}: uploading", flush=True)
        f = Path("".join(c if c.isalnum() or c in "_-" else "_" for c in key) + ".mp4")
        try:
            subprocess.run(["gh", "release", "download", os.getenv("TAG", "cyber-shorts"), "-p", f.name, "--clobber"], check=True)
            meta = q[key]["yt"]; title = meta["title"].replace(" #shorts", "")
            caption = f"{title}\n\nComment your answer! 👇\nFull Shorts on YouTube: GetYr_CYBERSEC\n\n#cybersecurity #ethicalhacking #networksecurity #cryptography #kalilinux #gate #reels"
            ready = social._ig_ready(f)
            try:  # direct upload first; Instagram often rejects it (ProcessingFailedError)
                if not os.getenv("IG_ACCESS_TOKEN"):
                    raise RuntimeError("no Instagram Login token")
                rec["ig"] = social._instagram_upload(ready, caption)
            except Exception as exc:  # noqa: BLE001 - backup: Instagram fetches a temporary public link
                print(f"direct upload failed ({exc}) - trying the public-link method")
                with social._PublicLink(ready) as url:
                    rec["ig"] = social._instagram(url, caption)
            print(f"Instagram Reel posted: {key}")
        except Exception as exc:  # noqa: BLE001 - retried next run
            print(f"::warning::Instagram Reel failed for {key}: {exc}")
        finally:
            f.unlink(missing_ok=True)
        STATE.write_text(json.dumps(state, indent=1))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "next":
        done = load()["done"]
        print(json.dumps([x["id"] for x in queue() if x["id"] not in done][: int(sys.argv[2])]))
    elif cmd == "sample":  # N varied ids for owner review: mostly stories plus numericals
        st = load(); q = [x for x in queue() if x["id"] not in st["done"]]
        pick = [i for i in ("s_active_modification", "s_passive_eavesdrop", "s_sqli_login", "s_dos_flood") if any(x["id"] == i for x in q)]
        pick += [x["id"] for x in q if x["id"].startswith("n_rsa_d_")][:1]
        print(json.dumps(pick[: int(sys.argv[2])]))
    elif cmd == "batches":  # split the whole queue into N render batches (JSON list of comma-joined ids)
        only = [a for a in os.environ.get("ONLY", "").split(",") if a]
        ids = [x["id"] for x in queue() if not only or x["id"] in only]; n = min(int(sys.argv[2]), max(1, len(ids)))
        print(json.dumps([",".join(ids[i::n]) for i in range(n)]))
    elif cmd == "make":
        ep = next(x for x in queue() if x["id"] == sys.argv[2])
        Path(sys.argv[3]).write_text(json.dumps(ep, ensure_ascii=False))
    elif cmd == "reels":
        reels()
    elif cmd == "upload":
        upload(sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4]), "--private" in sys.argv)
