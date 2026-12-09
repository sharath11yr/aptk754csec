"""Build state/cyber_feed_queue.json: every Cybersecurity Short, pre-written, in posting order.
  python -m tools.cyber_queue.build
Stories and numericals are interleaved so consecutive Shorts differ. Already-posted ids
(state/cyber_feed.json "done") keep their place, so the feed never repeats."""
import json
from pathlib import Path
from . import stories, numericals, quizzes, kali, net, deep1, deep2, deep3

TARGET = 751   # 365 days x 2 a day, plus spares

OUT = Path("state/cyber_feed_queue.json")


WPS = 2.62   # Kokoro af_heart words per second at speed 1.0 (measured on rendered in-depth Shorts)


def est(x, speed=None):
    """Estimated length in seconds: speech (at the Short's voice speed) + the pauses voice_short.py adds."""
    pads = sum(1.2 if b["role"] == "hook" else 0.8 if b["role"] in ("answer", "cta") else 0.35 for b in x["beats"])
    sp = speed or x.get("speed", 1.0)
    return sum(len(b["say"].split()) for b in x["beats"]) / (WPS * sp) + pads


def recap(x):
    """Short Shorts get a recap beat before the answer, built from their own step titles."""
    ex = [b for b in x["beats"] if b["role"] == "explain" and not b["show"].lower().startswith("the name")]
    pts = [b["show"].rstrip(".!?") for b in ex[:-1]][:5]
    say = "Quick recap. " + ". ".join(pts) + "."
    ia = next(i for i, b in enumerate(x["beats"]) if b["role"] == "answer")
    x["beats"].insert(ia, {"role": "explain", "show": "Recap", "say": say, "step": x["beats"][ia - 1]["step"]})


# Rendered over 90 s at the computed speed: pinned faster.
FAST = {"g_sub_192_14_238_199_20": 1.1, "g_sub_192_130_183_204_20": 1.1}


def pace(x):
    """Pick a natural voice speed (0.85-1.1) that puts the Short inside 62-86 s."""
    if est(x, 0.85) < 65 and not any(b["show"] == "Recap" for b in x["beats"]):
        recap(x)
    t = est(x, 1.0)
    x["speed"] = round(max(0.85, t / 66), 3) if t < 66 else round(min(1.1, t / 84), 3) if t > 84 else 1.0
    if x["speed"] < 1.0:   # slower: recompute from speech only
        sp = sum(len(b["say"].split()) for b in x["beats"]) / WPS; pads = t - sp
        x["speed"] = round(max(0.82, sp / (66 - pads)), 3)
    if x["id"] in FAST:   # spoken numbers run longer than the word count suggests
        x["speed"] = FAST[x["id"]]
    return x


DEEP = {**deep1.DEEP, **deep2.DEEP, **deep3.DEEP}
for _k, _v in deep3.KALI_EXTRA.items():
    DEEP[_k] = DEEP[_k] + [_v]
for _k, _v in deep3.MORE.items():
    DEEP[_k] = DEEP[_k] + _v


def deepen(x):
    """Replace a story's explanation beats with its in-depth narration, keeping hook, answer and CTA."""
    from .concepts.extra import EXTRA
    if x["id"] in EXTRA:   # concept Shorts: insert extra beats before the last explanation beat
        b = x["beats"]; add = [{"role": "explain", "show": s, "say": t, "step": st} for st, s, t in EXTRA[x["id"]]]
        x["beats"] = b[:-3] + add + b[-3:]
        return x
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


def concept_groups():
    import importlib, pkgutil
    from . import concepts
    mods = sorted(m.name for m in pkgutil.iter_modules(concepts.__path__) if m.name.startswith("c"))
    return [importlib.import_module(f".concepts.{m}", __package__).ITEMS for m in mods]


def main():
    n = numericals
    gate = [*n.rsa_d()[:2], *n.rsa_enc()[:1], *n.dh()[:2], *n.modinv()[:1], *n.modexp()[:1], *n.phi()[:1], *n.caesar()[:2],
            *n.key_count()[:1], *n.keyspace()[:1], *n.entropy()[:1], *net.subnets()[:2], *net.split()[:2]]   # one or two of each kind, no repeats
    q_ports, q_osi, q_cia = quizzes.groups()
    groups = [*concept_groups(), stories.build(), kali.build(), net.stories(), gate, q_ports, q_osi, q_cia[:6]]
    groups = [[pace(deepen(x)) for x in g] for g in groups]
    q = interleave(groups)
    ids = [x["id"] for x in q]; assert len(ids) == len(set(ids)), "duplicate ids"
    hooks = [x["beats"][0]["show"] for x in q]; assert len(hooks) == len(set(hooks)), "duplicate hooks"
    bad = [(x["id"], round(est(x))) for x in q if not 60 <= est(x) <= 88]
    assert not bad, f"{len(bad)} Shorts outside 60-88 s: {bad[:12]}"
    OUT.write_text(json.dumps(q, ensure_ascii=False, indent=0))
    print(f"{len(q)} Shorts written to {OUT}" + (f"  ({TARGET - len(q)} still to write)" if len(q) < TARGET else ""))


if __name__ == "__main__":
    main()
