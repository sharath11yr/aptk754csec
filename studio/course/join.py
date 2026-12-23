"""Join the rendered parts of one episode with its voice, then check the result.  python join.py <ep>"""
import json, pathlib, subprocess, sys
ep = sys.argv[1]; v = pathlib.Path("v") / ep; bs = json.load(open(v / "props.json"))["ep"]["beats"]; want = sum(b["frames"] for b in bs) / 30
root = pathlib.Path("parts"); got = {}
def number(d):  # part-<ep>-<i>; one artifact alone is unpacked without its folder, then part.txt knows the number
    return int(d.name.rsplit("-", 1)[1]) if d.name.startswith("part-") else int((d / "part.txt").read_text()) if (d / "part.txt").exists() else 0
for p in sorted(root.rglob("part[0-3].mp4")): got[(number(p.parent), int(p.stem[-1]))] = p  # a_old first, then b_new: a part made again replaces the old one
n = max(k[0] for k in got) + 1; assert sorted(got) == [(i, j) for i in range(n) for j in range(4)], f"missing parts: {sorted(got)}"
if n > 1 and (t := got[(0, 0)].parent / "thumb.jpg").exists(): pathlib.Path("thumb.jpg").write_bytes(t.read_bytes())  # long videos only
pathlib.Path("list.txt").write_text("".join(f"file '{got[k]}'\n" for k in sorted(got)))
ins, fl = [], []
for n, b in enumerate(bs):
    ins += ["-i", str(v / "audio" / b["audio"])]; fl.append(f"[{n}:a]aresample=48000,apad,atrim=0:{b['frames']/30}[a{n}]")
g = ";".join(fl) + ";" + "".join(f"[a{i}]" for i in range(len(bs))) + f"concat=n={len(bs)}:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11[o]"
run = lambda *a: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True)
run(*ins, "-filter_complex", g, "-map", "[o]", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "voice.m4a")
run("-f", "concat", "-safe", "0", "-i", "list.txt", "-i", "voice.m4a", "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart", f"{ep}.mp4")
for s in ("v:0", "a:0"):
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", s, "-show_entries", "stream=duration", "-of", "csv=p=0", f"{ep}.mp4"]).decode().strip().split(",")[0])
    print(s, round(d, 2), "s, expected", round(want, 2)); assert abs(d - want) < 0.5, "wrong length"
