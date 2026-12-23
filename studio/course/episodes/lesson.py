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
    def save(s):
        s.p.write_text(json.dumps(s.ep, indent=1, ensure_ascii=False)); w = sum(len(b["say"].split()) for b in s.ep["beats"]); print(s.ep["id"], len(s.ep["beats"]), "beats", w, "words, about", round(w / 145, 1), "min")
