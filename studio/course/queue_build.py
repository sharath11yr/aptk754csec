"""Writes queue.json: every lesson in order, its reels right after it. Reels from lesson 6 on only when their 50 to 60 second version is written (episodes/longer/)."""
import json, re
from pathlib import Path
H = Path(__file__).parent; E = [p.stem for p in (H / "episodes").glob("lx*.json")]; Q = []
for n in range(1, 100):
    L = f"lx{n:02d}"; reels = sorted((e for e in E if re.fullmatch(L + r"_r\d+", e)), key=lambda e: int(e.split("_r")[1])); long = [e for e in E if e.startswith(L) and e not in reels]
    Q += long + (reels if n <= 5 or (H / f"episodes/longer/{L}.py").exists() else [])
(H / "queue.json").write_text(json.dumps(Q, indent=1)); print(len(Q), "episodes,", sum(bool(re.search(r"_r\d+$", e)) for e in Q), "reels")
