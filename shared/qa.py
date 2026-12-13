"""QA: scene count, durations, loudness, size + a contact sheet (3 frames per shot) -> qa_sheet.jpg"""
import sys, os, json, subprocess, re
D = os.path.abspath(sys.argv[1]); name = os.path.basename(D); mp4 = os.path.join(D, name + ".mp4")
shots = json.load(open(os.path.join(D, "shots.json"))); total = shots[-1]["start"] + shots[-1]["dur"]
def run(*a): return subprocess.run(a, capture_output=True, text=True)
dur = float(run("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4).stdout)
ebu = run("ffmpeg", "-nostats", "-i", mp4, "-af", "ebur128", "-f", "null", "-").stderr
lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", ebu); vol = run("ffmpeg", "-i", mp4, "-af", "volumedetect", "-f", "null", "-").stderr
mx = re.findall(r"max_volume: (-?[\d.]+)", vol)
nscenes = len([f for f in os.listdir(os.path.join(D, "scenes")) if re.match(r"\d\d\.mp4", f)])
ok = nscenes == len(shots) and abs(dur - total) < 0.25
print(f"QA {name}: scenes {nscenes}/{len(shots)} dur {dur:.1f}s (expected {total:.1f}) size {os.path.getsize(mp4)/1e6:.0f}MB loudness {lufs[-1] if lufs else '?'} LUFS peak {mx[0] if mx else '?'} dB -> {'OK' if ok else 'PROBLEM'}")
tmp = os.path.join(D, "qa_tmp"); os.makedirs(tmp, exist_ok=True); n = 0
for s in shots:
    for f in (0.35, 0.5, 0.85):
        t = s["start"] + min(s["dur"] - 0.1, max(0.2, f * s["dur"] if f != 0.35 else 0.9))
        run("ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", mp4, "-frames:v", "1", "-vf", "scale=240:-1", os.path.join(tmp, f"f_{n:03d}.jpg")); n += 1
run("ffmpeg", "-v", "error", "-y", "-framerate", "1", "-i", os.path.join(tmp, "f_%03d.jpg"), "-vf", "tile=9x3:padding=4:color=black", "-frames:v", "1", os.path.join(D, "qa_sheet.jpg"))
subprocess.run(["rm", "-rf", tmp])
