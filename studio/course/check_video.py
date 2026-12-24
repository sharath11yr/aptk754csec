"""Check a finished video: sound level, black gaps, spoken words against the script, picture sheet, small preview.
  python check_video.py <ep> <video.mp4> <out_dir>"""
import difflib, json, re, subprocess, sys
from pathlib import Path
ep, vid, out = sys.argv[1], sys.argv[2], Path(sys.argv[3]); out.mkdir(parents=True, exist_ok=True); R = []
ff = lambda *a: subprocess.run(["ffmpeg", "-hide_banner", "-y", *a], capture_output=True, text=True).stderr
E = json.load(open(Path(__file__).parent / "episodes" / f"{ep}.json")); P = bool(E.get("portrait"))
pr = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,r_frame_rate:format=duration,size", "-of", "json", vid])); dur = float(pr["format"]["duration"]); R.append(json.dumps(pr))
log = ff("-i", vid, "-af", "ebur128=peak=true", "-vf", "blackdetect=d=1.2:pix_th=0.02", "-f", "null", "-"); R += re.findall(r"black_start.*", log) + [x.strip() for x in log.splitlines()[-14:] if re.search(r"I:|Peak:|LRA:", x)]
from course_empty import empty
R += [f"empty stage {a:.1f}-{b:.1f} s" for a, b in empty(vid)] or ["no empty stage"]
n = 24; ff("-i", vid, "-vf", f"fps={n}/{dur},scale={'300' if P else '620'}:-1,tile={'8x3' if P else '4x6'}", "-frames:v", "1", "-q:v", "4", str(out / f"{ep}.jpg"))
ff("-i", vid, "-vf", "scale=" + ("540:-2" if P else "-2:540"), "-c:v", "libx264", "-crf", "27", "-preset", "slow", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(out / f"{ep}.mp4"))
from faster_whisper import WhisperModel
seg, _ = WhisperModel("small.en", device="cpu", compute_type="int8").transcribe(vid); heard = " ".join(s.text for s in seg)
W = lambda t: re.findall(r"[a-z0-9']+", t.lower().replace("|", "").replace("’", "'"))
a, b = W(" ".join(x["say"] for x in E["beats"])), W(heard); m = difflib.SequenceMatcher(None, a, b, autojunk=False); R.append(f"speech match {m.ratio():.3f}")
R += [f"  script: {' '.join(a[i1:i2])!r}  heard: {' '.join(b[j1:j2])!r}" for op, i1, i2, j1, j2 in m.get_opcodes() if op != "equal"]
from course_verdict import verdict
lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", log); why = verdict(P, dur, float(lufs[-1]) if lufs else None, len(re.findall(r"black_start", log)), empty(vid), m.ratio()); R.append("VERDICT " + ("good" if not why else "; ".join(why)))
(out / f"{ep}.json").write_text(json.dumps({"ok": not why, "why": why}))
(out / f"{ep}.txt").write_text("\n".join(R)); print("\n".join(R))
