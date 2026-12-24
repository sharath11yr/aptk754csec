"""Writes queue.json: playlist after playlist, every lesson in order, its reels right after it. Reels only when their 50 to 60 second version is written (episodes/longer/); Linux 1 to 5 are the old short ones."""
import json, re
from pathlib import Path
H = Path(__file__).parent; Q = []
for c in ("lx", "nw", "sb"):  # Linux, Networking, Security Basics
    E = [p.stem for p in (H / "episodes").glob(c + "[0-9]*.json")]
    for n in range(1, 100):
        L = f"{c}{n:02d}"; reels = sorted((e for e in E if re.fullmatch(L + r"_r\d+", e)), key=lambda e: int(e.split("_r")[1])); long = [e for e in E if e.startswith(L) and e not in reels]
        Q += long + (reels if (c == "lx" and n <= 5) or (H / f"episodes/longer/{L}.py").exists() else [])
(H / "queue.json").write_text(json.dumps(Q, indent=1)); print(len(Q), "episodes,", sum(bool(re.search(r"_r\d+$", e)) for e in Q), "reels")
