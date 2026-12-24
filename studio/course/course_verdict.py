"""May a finished video go public? Real faults only; small things are corrected by a person.
  python course_verdict.py <run> <dir>     writes the results <dir>/<ep>.json into state/course_checked.json on main"""
import json, os, subprocess, sys, time
from pathlib import Path


def verdict(portrait: bool, dur: float, lufs, black: int, empty: list, speech: float) -> list:
    why = []; lo, hi = (12, 90) if portrait else (240, 1500)
    if not lo <= dur <= hi: why.append(f"length {dur:.0f} s")
    if lufs is None or not -18 <= lufs <= -12: why.append(f"sound level {lufs}")
    if black: why.append("black picture")
    if any(b - a >= 3 for a, b in empty) or sum(b - a for a, b in empty) >= 8: why.append("empty stage")
    if speech < 0.85: why.append(f"speech match {speech:.2f}")
    return why


def save(run: str, folder: Path) -> None:
    new = {f.stem: {**json.loads(f.read_text()), "run": run} for f in folder.glob("??[0-9]*.json")}; p = Path("state/course_checked.json"); git = lambda *a: subprocess.run(["git", *a], check=True)
    assert new, "nothing was checked"
    for i in range(6):
        try:
            git("fetch", "-q", "origin", "main"); git("checkout", "-q", "-B", "main", "FETCH_HEAD")
            p.write_text(json.dumps((json.loads(p.read_text()) if p.exists() else {}) | new, indent=1)); git("add", str(p))
            if not subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode: return
            git("commit", "-qm", "Course: finished videos checked [skip ci]"); git("push", "-q", "origin", "main"); return
        except subprocess.CalledProcessError: time.sleep(4 * (i + 1))
    raise SystemExit("could not save the result")


if __name__ == "__main__":
    save(sys.argv[1], Path(sys.argv[2])); bad = {f.stem: w for f in Path(sys.argv[2]).glob("??[0-9]*.json") if (w := json.loads(f.read_text())["why"])}
    bad |= {e: ["it could not be checked"] for e in os.environ.get("EPS", "").split(",") if e and not (Path(sys.argv[2]) / f"{e}.json").exists()}
    for e, w in bad.items(): print(f"::error::{e} stays private: {'; '.join(w)}")
    raise SystemExit(bool(bad))
