import json, os, sys, soundfile as sf, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from align import word_times
from kokoro_onnx import Kokoro
D = os.path.abspath(os.environ["VIDEO_DIR"])
M = os.environ.get("KOKORO_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "models"))
k = Kokoro(os.path.join(M, "kokoro-v1.0.int8.onnx"), os.path.join(M, "voices-v1.0.bin"))
lines = json.load(open(os.path.join(D, "lines.json")))
try: SP = float(json.load(open(os.path.join(D, "config.json"))).get("speed", 1.05))
except Exception: SP = 1.05
out = []
for i, (sid, txt) in enumerate(lines):
    a, sr = k.create(txt, voice="am_michael", speed=SP, lang="en-us")
    idx = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, idx[0] - 200):idx[-1] + 800]
    sf.write(os.path.join(D, f"vo_{i:02d}.wav"), a, sr)
    wl = []
    for w in txt.split():
        wa, _ = k.create(w.strip(".,!?;:"), voice="am_michael", speed=SP, lang="en-us"); ix = np.where(np.abs(wa) > 0.01)[0]
        wl.append((ix[-1] - ix[0]) / sr if len(ix) else 0.15)
    out.append({"id": sid, "text": txt, "dur": len(a) / sr, "words": word_times(txt, a, sr, wl)}); print(sid, round(len(a) / sr, 2))
json.dump(out, open(os.path.join(D, "vo.json"), "w"), indent=1)
