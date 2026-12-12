import os, json, numpy as np, soundfile as sf
D = os.path.dirname(os.path.abspath(__file__))
sr = 24000
shots = json.load(open(os.path.join(D,"shots.json")))
total = shots[-1]["start"] + shots[-1]["dur"]
N = int(total * sr) + sr
voice = np.zeros(N)
for i, s in enumerate(shots):
    a, r = sf.read(os.path.join(D,f"vo_{i:02d}.wav")); assert r == sr
    st = int((s["start"] + 0.15) * sr); voice[st:st + len(a)] += a
# music: plucked arpeggios
rng = np.random.default_rng(1)
def pluck(f, dur, amp):
    n = int(dur * sr); p = int(sr / f)
    buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * 0.996
    return out * amp
def hz(m): return 440 * 2 ** ((m - 69) / 12)
prog = [[60, 64, 67, 72], [55, 59, 62, 67], [57, 60, 64, 69], [53, 57, 60, 65]]
bpm = 100; e = 60 / bpm / 2
music = np.zeros(N)
cache = {}
t = 0.0; k = 0
pattern = [0, 1, 2, 3, 2, 1, 2, 3]
while t < total:
    ch = prog[(k // 8) % 4]
    m = ch[pattern[k % 8]] + 12
    key = m
    if key not in cache: cache[key] = pluck(hz(m), 0.9, 0.5)
    st = int(t * sr); seg = cache[key][: N - st]; music[st:st + len(seg)] += seg
    if k % 8 == 0:
        b = ch[0] - 12
        if ("b", b) not in cache: cache[("b", b)] = pluck(hz(b), 1.8, 0.7)
        seg = cache[("b", b)][: N - st]; music[st:st + len(seg)] += seg
    t += e; k += 1
music /= np.max(np.abs(music)) + 1e-9
fade = np.ones(N); fl = int(1.5 * sr); end = int(total * sr)
fade[end - fl:end] = np.linspace(1, 0, fl); fade[end:] = 0
mix = voice * 1.0 + music * 0.11 * fade
mix = mix[:end]
mix /= max(1.0, np.max(np.abs(mix)) / 0.95)
sf.write(os.path.join(D,"mix.wav"), mix, sr)
print("ok", total)
