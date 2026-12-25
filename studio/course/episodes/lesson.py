"""Helper for lesson files. A scene = one 3D set (src/kit.tsx) and its beats of speech. "|" before a word = animation cue on that word.
Every cue a set uses is checked against the script, so an animation can never wait for a word that is not there."""
import json, pathlib, re
CUE = re.compile(r"\d+(\.\d+)?$")
def refs(o, key=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("at", "until", "open", "bad", "on", "off", "press", "hl", "hot") and not isinstance(v, (dict,)): yield from (v if isinstance(v, list) else [v])
            else: yield from refs(v, k)
    elif isinstance(o, list):
        for v in o: yield from refs(v, key)
# a teacher speaks in short forms; the script is written out and shortened here (a "|" cue between the words is kept)
SHORT = [("does not", "doesn't"), ("do not", "don't"), ("did not", "didn't"), ("is not", "isn't"), ("are not", "aren't"), ("cannot", "can't"), ("could not", "couldn't"), ("It is", "It's"), ("it is", "it's"), ("That is", "That's"), ("that is", "that's"), ("Let us", "Let's"), ("let us", "let's"), ("We will", "We'll"), ("we will", "we'll"), ("you will", "you'll"), ("You will", "You'll"), ("They are", "They're")]
def natural(t):
    for a, b in SHORT: t = re.sub(rf"\b{a}\b(?![.,?!])", b, t)
    return t
OPEN = {k: (t, h) for f in sorted((pathlib.Path(__file__).parent / "longer").glob("openings_*.txt")) for k, t, h in (l.split("|", 2) if l.count("|") == 2 else (l.split("|", 1)[0], *l.split("|", 1)[1].rsplit("|", 1)) for l in f.read_text().splitlines() if l and l[0] != "#")}
class Lesson:
    def __init__(s, file, id, title, yt, portrait=False, speed=0.95):
        s.p = pathlib.Path(file).with_suffix(".json"); s.ep = dict(id=id, title=title, yt=yt, chapters={}, sets={}, kokoro_voice="af_heart", speed=speed, beats=[], early=[])
        if portrait: s.ep["portrait"] = True; s.p = s.p.parent / f"{id}.json"
    def scene(s, name, chapter, set, *beats):
        s.ep["chapters"][name] = chapter; s.ep["sets"][name] = set; B = [b if isinstance(b, tuple) else (b, "") for b in beats]
        for say, cap in B: s.ep["beats"].append(dict(scene=name, say=natural(" ".join(say.split())), cap=cap))
        n = [b[0].count("|") for b in B]
        for r in refs(set):
            assert CUE.match(str(r)), f"{s.ep['id']} {name}: bad cue {r!r}"
            b, c = (str(r).split(".") + ["0"])[:2]; assert int(b) < len(n) and int(c) <= n[int(b)], f"{s.ep['id']} {name}: no cue {r} (beats have {n})"
    def doubts(s, *items):
        """Common doubts, each one a small 3D scene with its own picture and example: (question, items, colour, beat, beat ...)."""
        for i, (q, it, acc, *beats) in enumerate(items): s.scene(f"d{i + 1}", f"Common doubt: {q}", dict(type="stage", acc=acc, items=it), *beats)
    def early(s, *names):
        """"scene.2": the first picture of sentence 2 (counted from 0) comes at once, so nobody listens to an empty screen."""
        for n in names: a, b = n.split("."); assert int(b) < sum(x["scene"] == a for x in s.ep["beats"]), f"no sentence {n}"
        s.ep["early"] += names
    def longer(s):
        """Reels of 50 to 60 seconds (owner's rule): episodes/longer/lxNN.py adds the opening question and the scene "where is it used?".
        R = {reel number: dict(hook="Did you ever wonder ...?", pic=(text or model, colour), uses=[(model, title, below, colour), ...], say="Where ...? |first |second |third", cut=[(old, new)])}"""
        if s.ep.pop("acted", 0): return  # an acted reel is complete by itself
        f = s.p.parent / "longer" / f"{s.ep['id'][:4]}.py"; n = s.ep["id"].split("_r")[-1]
        if not s.ep.get("portrait") or not f.exists(): return
        g = {}; exec(f.read_text(), g); m = g["R"].get(int(n)); assert m, f"{s.ep['id']}: nothing in {f.name}"
        topic = OPEN[f"{s.ep['id'][:4]} {n}"]; m["hook"] = topic[1]  # the owner's rule: the first sentence says what the reel is about, and the topic stands on the screen from the first moment
        for old, new in m.get("cut", []):
            hit = [b for b in s.ep["beats"] if natural(old) in b["say"]]; assert len(hit) == 1, f"{s.ep['id']}: {old!r} is there {len(hit)} times"; hit[0]["say"] = hit[0]["say"].replace(natural(old), natural(new)).strip()
        ch = list(s.ep["chapters"].values())[0]; body, end = [b for b in s.ep["beats"] if b["scene"] != "end"], [b for b in s.ep["beats"] if b["scene"] == "end"]; acc = list(s.ep["sets"].values())[0].get("acc", "green"); s.ep["beats"] = []
        size = dict(phone=1.0, laptop=0.56, rack=1.0, person=1.5, lock=2.0, disk=2.4, car=1.0, mon=1.7, cpu=1.7, ram=1.6, oldpc=1.0, heli=1.3)
        shift = dict(laptop=-1.3, mon=-1.6, car=-0.8, person=-0.15)
        def model(k, x, y, at, z, c="blue", **e): return dict(k=k, pos=[x, y + shift.get(k, 0) * z, 0], s=size[k] * z, at=at, color=c, **(dict(lines=[dict(t="", p="asha@lab:~$", at="0")], fs=110, title="") if k == "laptop" else dict(lines=[]) if k == "oldpc" else {}), **e)
        t, c = m["pic"]; big = [model(t, 0, 1.7, "0", 1.25, c, rot=[0, 0.25, 0])] if t in size else [dict(k="block", t=t, pos=[0, 1.9, 0], size=[8.0, 2.7, 1.4], color=c, at="0", mono=m.get("mono", True), h=1.3, hot=["0.2"], hold=400, to=[dict(at="0.1", pos=[0, 2.3, 0.8], len=24)])]
        a = re.split(r"(?<=[.?!]) ", m["hook"]); q = re.split(r"(?<=,) ", " ".join(a[:-1])); q = " ".join(q[:-1]) + " |" + q[-1] if len(q) > 1 else (w := q[0].split(), " ".join(w[:len(w) // 2]) + " |" + " ".join(w[len(w) // 2:]))[1]; hook = f"{q.strip()} |{a[-1]}"  # two cues: the middle of the question, and the last sentence
        go = natural(a[-1]).rstrip(".!"); gy = -3.9 if t == "oldpc" else -2.2; v = m.get("v", int(n) % 3)  # three different openings: question mark, a person who wonders, the thing comes close
        import textwrap; gl = next(l for l in (textwrap.wrap(go, max(len(go) // k + 5, 10)) for k in ((1,) if len(go) <= 22 else (2,) if len(go) <= 46 else (3,))) if l); gh = min(1.05, 15 / max(map(len, gl)))  # a long sentence stands in two or three lines, so it stays readable
        more = [[dict(k="text", t="?", pos=[0, -5.5, 0.4], h=2.8, color="amber", at="0", d=4, flat=False, until="0.2", to=[dict(at="0", d=4, pos=[0, gy, 0.4], len=26), dict(at="0.1", pos=[0, gy - 0.7, 1.6], len=20)])],
                [dict(k="person", pos=[-5.5, -3.4, 0], s=1.7, color="blue", at="0", until="0.2", to=[dict(at="0", pos=[-1.3, -3.4, 0], len=26)]), *[dict(k="text", t="?", pos=[1.0 + q * 1.1, -1.9 - q * 0.8, 0.3], h=1.5 - q * 0.3, color="amber", at="0.1", d=q * 7, flat=False, until="0.2") for q in range(3)]], []][v]
        if v == 2:
            for o in big: o.pop("rot", None); o["to"] = [dict(at="0", pos=[0, o["pos"][1] - 2.2, 3.0], len=40), dict(at="0.2", pos=o["pos"][:2] + [0.8], len=24)]
        s.scene("hook", topic[0], dict(type="stage", acc=acc, items=[*big, *more, *[dict(k="text", t=l, pos=[0, gy - (0.6 if v == 2 else 0) - i * 1.15 * gh, 0.4], h=gh, color="green", at="0.2", d=6 + i * 4) for i, l in enumerate(gl)]]), hook)
        s.ep["beats"] += body; U = m["uses"]; g3 = {2: (2.2, -2.2), 3: (3.2, -0.2, -3.6)}[len(U)]
        s.scene("uses", m.get("uch", "Where is it used?"), dict(type="stage", acc=acc, items=[q for i, (k, a, b, c) in enumerate(U) for q in (
            model(k, -3.05 - 0.15 * (k == "disk"), g3[i], f"0.{i + 1}", 0.52 if k == "disk" else 0.68, c, rot=[0, 0.25, 0]), dict(k="block", t=a, sub=b, subh=0.68, pos=[1.35, g3[i], 0], size=[5.6, 2.5, 0.9], color=c, at=f"0.{i + 1}", d=5, h=0.68, hot=[f"0.{i + 1}"]))]), m["say"])
        s.ep["beats"] += end
        w = sum(len(b["say"].split()) for b in s.ep["beats"]); assert 112 <= w <= 147, f"{s.ep['id']}: {w} words, 50 to 60 seconds need 118 to 145"
    def save(s):
        s.longer()
        for o in (s.ep.get("yt") or {}).get("thumb", {}).get("items", []):  # words in the boxes of a thumbnail must be readable on a phone
            if o.get("k") == "block" and o.get("t") and not o.get("h"): o["h"] = round(min(1.25, o["size"][1] * 0.62, o["size"][0] * 0.86 / (len(o["t"]) * 0.53)), 2)
        s.p.write_text(json.dumps(s.ep, indent=1, ensure_ascii=False)); w = sum(len(b["say"].split()) for b in s.ep["beats"]); print(s.ep["id"], len(s.ep["beats"]), "beats", w, "words, about", round(w / 145, 1), "min")
