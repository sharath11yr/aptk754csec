"""Shared helpers for the Cybersecurity Shorts queue (state/cyber_feed_queue.json)."""
import re

TAGS = ["cybersecurity", "network security", "cryptography", "ethical hacking", "gate cse", "information security", "shorts"]
L = {  # actor layouts (panel 1000 x 900)
    "A": {"label": "Alice", "x": 150, "y": 600, "color": "blue"},
    "B": {"label": "Bob", "x": 850, "y": 600, "color": "green"},
    "M": {"label": "Mallory", "icon": "hacker", "x": 500, "y": 300, "color": "red"},
    "E": {"label": "Eve", "icon": "hacker", "x": 500, "y": 300, "color": "violet"},
    "S": {"label": "Server", "icon": "server", "x": 820, "y": 560, "color": "blue"},
    "U": {"label": "You", "icon": "laptop", "x": 170, "y": 580, "color": "blue"},
    "X": {"label": "Attacker", "icon": "hacker", "x": 170, "y": 300, "color": "red"},
    "D": {"label": "Database", "icon": "db", "x": 820, "y": 560, "color": "blue"},
    "F": {"label": "Firewall", "icon": "wall", "x": 500, "y": 560, "color": "red"},
    "R": {"label": "Router", "icon": "router", "x": 500, "y": 600, "color": "blue"},
}


def actors(*ids, **over):
    out = {}
    for i in ids:
        a = dict(L[i[0]]); a.update(over.get(i, {})); out[i] = a
    return out


def say_text(s: str) -> str:
    """Make on-screen text speakable for Kokoro."""
    rep = [("≡", " is congruent to "), ("×", " times "), ("·", " times "), ("⁻¹", " inverse"), ("φ", "phi "), ("≠", " is not "),
           ("→", " to "), ("≈", " about "), ("%", " percent"), ("^", " to the power "), ("=", " equals "), ("“", ""), ("”", "")]
    s = re.sub(r"₹\s?([\d,]+)", r"\1 rupees", s)
    for a, b in rep:
        s = s.replace(a, b)
    s = re.sub(r"\bmod\b", " mod ", s)
    return re.sub(r"\s+", " ", s).strip()


def ep(id, hook, visual, explain, answer, cta, tags=(), hook_say=None, ans_say=None, think=None, desc=None):
    """explain: list of (show, say, step). think: (show, step) adds a pause-and-think beat before the answer."""
    beats = [{"role": "hook", "show": hook, "say": hook_say or say_text(hook), "step": 0}]
    for show, say, step in explain:
        beats.append({"role": "explain", "show": show, "say": say, "step": step})
    last = explain[-1][2] if explain else 0
    if think:
        beats.append({"role": "explain", "show": think[0], "say": "Pause and work it out.", "think": True, "step": think[1]})
    beats.append({"role": "answer", "show": answer, "say": ans_say or say_text(answer), "step": last})
    beats.append({"role": "cta", "show": cta, "say": "Comment your answer! " + cta, "step": last})
    title = hook if len(hook) <= 90 else hook[:87] + "..."
    bullets = "\n".join("• " + s for s, _, _ in explain if s)
    d = desc or f"{hook}\n\n{bullets}\n\nAnswer: {answer}\n\n{cta}\nComment your answer! New cybersecurity Shorts every day.\n\n#shorts #cybersecurity #networksecurity #cryptography #GATE"
    words = sum(len(b["say"].split()) for b in beats)
    return {"id": id, "engine": "kokoro", "kokoro_voice": "af_heart", "speed": 1.0, "visual": visual, "beats": beats,
            "answer": answer, "words": words,
            "yt": {"title": f"{title} #shorts", "description": d, "tags": list(dict.fromkeys(list(tags) + TAGS))}}
