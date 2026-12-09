"""Compact notation for concept Shorts, so hundreds of distinct stories can be written by hand.

actors: "A:Alice:person:blue:L | M:Mallory:hacker:red:T"   (position: preset name or "x,y")
steps:  one string per visual step, actions separated by " ; ", e.g.
        'send A B "₹100" via=M edit="₹9000" ; mark B "tampered" c=red'
beats:  [(step, on-screen text, narration), ...]  - the term is named only in the answer."""
import shlex
from .common import ep

POS = {"L": (150, 600), "R": (850, 600), "T": (500, 280), "C": (500, 600), "TL": (160, 250), "TR": (840, 250), "BL": (160, 790),
       "BR": (840, 790), "ML": (330, 450), "MR": (670, 450), "B": (500, 790), "LL": (150, 420), "RR": (850, 420), "TC": (500, 150)}
ICON = {"p": "person", "h": "hacker", "s": "server", "d": "db", "l": "laptop", "w": "wall", "c": "cloud", "r": "router", "b": "bug",
        "ph": "phone", "t": "tower", "sat": "sat"}


def actors(spec):
    out = {}
    for part in spec.split("|"):
        f = [x.strip() for x in part.split(":")]
        aid, (icon, color, pos) = f[0], f[-3:]; label = ":".join(f[1:-3])   # labels may contain ':'

        x, y = POS[pos] if pos in POS else map(int, pos.split(","))
        out[aid] = {"label": label, "icon": ICON.get(icon, icon), "x": x, "y": y, "color": color}
    return out


KEYS = {"c", "via", "edit", "copy", "t0", "t1", "arc", "dx", "dy", "n", "w", "label", "icon", "color"}


def act(s):
    t = shlex.split(s); a = t[0]
    iskw = lambda x: "=" in x and x.split("=", 1)[0] in KEYS
    pos = [x for x in t[1:] if not iskw(x)]; kw = dict(x.split("=", 1) for x in t[1:] if iskw(x))
    flags = {f for f in ("lock", "back", "dash", "down") if f in pos}; pos = [x for x in pos if x not in flags]
    o = {"a": a}
    if a == "send":
        o.update({"from": pos[0], "to": pos[1], "msg": pos[2] if len(pos) > 2 else ""})
    elif a == "flood":
        o.update({"from": pos[0].split(",") if "," in pos[0] else pos[0], "to": pos[1], "msg": pos[2] if len(pos) > 2 else "req"})
    elif a == "block":
        o.update({"from": pos[0], "at": pos[1], "msg": pos[2] if len(pos) > 2 else ""})
    elif a in ("mark", "say"):
        o.update({"who": pos[0], "text": pos[1]})
    elif a in ("key", "infect", "hot", "swap"):
        o["who"] = pos[0]
        if len(pos) > 1:
            o["label"] = pos[1]
    elif a in ("link", "tunnel"):
        o.update({"from": pos[0], "to": pos[1]})
        if len(pos) > 2:
            o["label"] = pos[2]
    elif a == "spread":
        o.update({"from": pos[0], "to": pos[1].split(",")})
    for f in flags:
        o[f] = True
    for k, v in kw.items():
        o[k] = float(v) if k in ("t0", "t1", "arc", "dx", "dy", "n", "w") else (ICON.get(v, v) if k == "icon" else v)
    if "n" in o:
        o["n"] = int(o["n"])
    return o


def story(spec, steps):
    return {"kind": "story", "actors": actors(spec), "acts": [[act(a) for a in s.split(" ; ") if a.strip()] for s in steps]}


def C(id, hook, spec, steps, beats, answer, cta, tags=(), ans_say=None):
    """A story concept Short."""
    return ep(id, hook, story(spec, steps), [(s, n, st) for st, s, n in beats], answer, cta, tags=tags, ans_say=ans_say)


def V(id, hook, visual, beats, answer, cta, tags=(), ans_say=None):
    """A concept Short with any other scene (term, table, layers, triad, math, stack, inject, hash)."""
    return ep(id, hook, visual, [(s, n, st) for st, s, n in beats], answer, cta, tags=tags, ans_say=ans_say)


def TERM(id, hook, cmd, out, hl, beats, answer, cta, tags=(), ans_say=None):
    e = V(id, hook, {"kind": "term", "cmd": cmd, "out": out, "hl": hl}, beats, answer, cta, tags=list(tags) + ["kali linux", "linux"], ans_say=ans_say)
    e["yt"]["description"] += "\n\nOnly scan or test systems you own or have written permission for."
    return e
