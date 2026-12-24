"""Short names for the things that stand in a scene (used from lesson 46 on)."""
from lesson import Lesson
def _clean(f): return lambda *a, **k: f(*a, **{x: y for x, y in k.items() if y is not None})
T = _clean(lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k))
B = _clean(lambda t, x, y, at, size=(3, 1.2, 0.5), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k))
def W(pts, at, color="amber", **k): return dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.07), **k)
P = "asha@lab:~$"
def line(t, at, **k): return dict(t=t, at=at, **k)
def cmd(t, at, **k): return dict(t=t, p=k.pop("p", "$"), at=at, type=True, **k)
def lap(lines, at="0", x=-3.0, y=-1.7, s=1.2, **k):
    assert all("t" in l for l in lines), f"a terminal line has no text t: {lines}"
    return dict(k="laptop", pos=[x, y, 0], s=s, at=at, title=k.pop("title", "Terminal"), fs=k.pop("fs", 50), lines=lines, **k)
def row(t, y, at="0", c="steel", x=0, w=11, h=0.42, **k): return B(t, x, y, at, (w, 0.8, 0.6), c, mono=True, h=h, **k)
def go(x0, x1, y, at="0", c="amber", **k): return W([[x0, y, 0], [(x0 + x1) / 2, y + 0.12, 0.1], [x1, y, 0]], at, c, **k)
def down(x, y0, y1, at="0", c="amber", **k): return W([[x, y0, 0], [x + 0.02, (y0 + y1) / 2, 0.1], [x, y1, 0]], at, c, **k)
def M(k, x, y, at, s=1.0, color="blue", **e): return dict(k=k, pos=[x, y, 0], at=at, s=s, color=color, **e)
COURSE = dict(lx=("Linux for Cyber Security", "#linux #cybersecurity #linuxforbeginners", ["linux", "linux security", "learn linux"]), nw=("Networking for Cyber Security", "#networking #cybersecurity #computernetworks", ["networking", "computer networks", "network security"]),
    sb=("Security Basics", "#cybersecurity #securitybasics #onlinesafety", ["cyber security", "cyber security basics", "learn cyber security"]))
def lesson(file, n, short, title, desc, points, app, cmds, thumb, tags, c="lx"):
    """A long lesson: the text under the video is built in the same way every time."""
    return Lesson(file, f"{c}{n:02d}", short, dict(title=f"{title} | {COURSE[c][0]} {n:02d}", playlist=COURSE[c][0],
        description=desc + "\n\nIn this lesson:\n" + "\n".join("- " + p for p in points) + f"\n- Real applications: {app}\n- Four common doubts, and three practice questions{chr(10) * 2 + "Commands in this lesson: " + cmds if cmds else ""}\n\nPractise only on systems that are yours, or where you have permission.\n\nWatch the playlist in order. Every video builds on the last one.\n\n{COURSE[c][1]}",
        thumb={**thumb, **({"badge": {"nw": "NET", "sb": "SEC"}[c]} if c != "lx" else {})}, tags=[COURSE[c][2][0], *tags, *COURSE[c][2][1:], "cyber security course"]))
def thumb2(l1, l2, a, ca, b, cb): return dict(lines=[l1, l2], items=[B(a, -4.4, -0.9, "0", (7.0, 2.0, 0.9), ca, mono=True), B(b, 4.4, -0.9, "0", (7.0, 2.0, 0.9), cb, mono=True, hot=["0"], hold=400)])
def reels(file, n, tag, c="lx"):
    def reel(i, title, desc, yt=None): return Lesson(file, f"{c}{n:02d}_r{i}", title, dict(title=(yt or title) + " #shorts", description=desc + f"\n\nFull lesson: {COURSE[c][0]}, lesson {n}, on this channel.\n\n#shorts #{COURSE[c][2][0]} #cybersecurity", tags=[*COURSE[c][2], COURSE[c][2][0] + " shorts", "cyber security", tag]), portrait=True, speed=0.98)
    return reel
def END(L, say, a, b): L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say); L.save()
def rw(t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k): return B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
def head(L, text, n, say): L.scene("title", "", dict(type="title", text=text, n=n, at="0.1", course=COURSE[L.ep["id"][:2]][0].upper()), say)
