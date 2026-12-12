import json, os, sys, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
D = os.path.abspath(os.environ["VIDEO_DIR"])
M = os.environ.get("KOKORO_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "models"))
k = Kokoro(os.path.join(M, "kokoro-v1.0.int8.onnx"), os.path.join(M, "voices-v1.0.bin"))
lines = json.load(open(os.path.join(D, "lines.json")))
out = []
for i, (sid, txt) in enumerate(lines):
    a, sr = k.create(txt, voice="am_michael", speed=1.05, lang="en-us")
    idx = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, idx[0] - 200):idx[-1] + 800]
    sf.write(os.path.join(D, f"vo_{i:02d}.wav"), a, sr)
    out.append({"id": sid, "text": txt, "dur": len(a) / sr}); print(sid, round(len(a) / sr, 2))
json.dump(out, open(os.path.join(D, "vo.json"), "w"), indent=1)
