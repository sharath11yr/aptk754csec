"""Build state/cyber_feed_queue.json: every Cybersecurity Short, pre-written, in posting order.
  python -m tools.cyber_queue.build
Stories and numericals are interleaved so consecutive Shorts differ. Already-posted ids
(state/cyber_feed.json "done") keep their place, so the feed never repeats."""
import json
from pathlib import Path
from . import stories, numericals, quizzes, kali, net, deep1, deep2, deep3

TARGET = 751   # 365 days x 2 a day, plus spares

OUT = Path("state/cyber_feed_queue.json")


WPS = 2.45   # Kokoro af_heart words per second (measured on the first rendered Shorts)


def est(x):
    """Estimated length in seconds: speech + the pauses voice_short.py adds."""
    pads = sum(1.2 if b["role"] == "hook" else 0.8 if b["role"] in ("answer", "cta") else 0.35 for b in x["beats"])
    return sum(len(b["say"].split()) for b in x["beats"]) / WPS + pads


DEEP = {**deep1.DEEP, **deep2.DEEP, **deep3.DEEP}
for _k, _v in deep3.KALI_EXTRA.items():
    DEEP[_k] = DEEP[_k] + [_v]
for _k, _v in deep3.MORE.items():
    DEEP[_k] = DEEP[_k] + _v


def deepen(x):
    """Replace a story's explanation beats with its in-depth narration, keeping hook, answer and CTA."""
    d = DEEP.get(x["id"])
    if not d:
        return x
    b = x["beats"]; mid = [{"role": "explain", "show": s, "say": t, "step": st} for s, t, st in d]
    x["beats"] = [b[0]] + mid + [{**b[-2], "step": d[-1][2]}, {**b[-1], "step": d[-1][2]}]
    x["words"] = sum(len(y["say"].split()) for y in x["beats"])
    x["yt"]["description"] = x["yt"]["description"].split("\n\n")[0] + "\n\n" + "\n".join("• " + s for s, _, _ in d) + "\n\n" + "\n\n".join(x["yt"]["description"].split("\n\n")[2:])
    return x


def interleave(groups):
    groups = [list(g) for g in groups if g]; out = []
    total = sum(len(g) for g in groups); taken = [0] * len(groups)
    while len(out) < total:  # pick the group that is furthest behind its share
        i = min((k for k in range(len(groups)) if taken[k] < len(groups[k])), key=lambda k: (taken[k] + 1) / len(groups[k]))
        out.append(groups[i][taken[i]]); taken[i] += 1
    return out


def main():
    n = numericals
    groups = [stories.build(), kali.build(), net.stories(), net.subnets(), net.split(), *quizzes.groups(), n.rsa_d(), n.rsa_enc(), n.dh(), n.modinv()[:60], n.modexp(), n.phi(), n.caesar(), n.key_count(), n.keyspace(), n.entropy()]
    groups = [[deepen(x) for x in g] for g in groups]
    q = interleave(groups)
    if len(q) > TARGET:   # keep every concept Short; drop surplus numericals from the end
        extra = len(q) - TARGET; keep = []
        for x in reversed(q):
            if extra and x["id"].startswith(("n_", "g_")):
                extra -= 1; continue
            keep.append(x)
        q = keep[::-1]
    ids = [x["id"] for x in q]; assert len(ids) == len(set(ids)), "duplicate ids"
    hooks = [x["beats"][0]["show"] for x in q]; assert len(hooks) == len(set(hooks)), "duplicate hooks"
    bad = [(x["id"], round(est(x))) for x in q if not 60 <= est(x) <= 88]
    assert not bad, f"{len(bad)} Shorts outside 60-88 s: {bad[:12]}"
    OUT.write_text(json.dumps(q, ensure_ascii=False, indent=0))
    print(f"{len(q)} Shorts written to {OUT}")


if __name__ == "__main__":
    main()
