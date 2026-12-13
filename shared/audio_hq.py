"""Voice + synthesized sound effects + reverbed pad/pluck music with sidechain ducking."""
import os, sys, json, numpy as np, soundfile as sf
from scipy import signal
D = os.path.abspath(os.environ["VIDEO_DIR"]); sys.path.insert(0, D)
from script import LABELS, SFX
sr = 24000; rng = np.random.default_rng(5)
shots = json.load(open(os.path.join(D, "shots.json")))
total = shots[-1]["start"] + shots[-1]["dur"]; N = int(total * sr) + sr; end = int(total * sr)
def lp(x, fc): b, a = signal.butter(2, fc / (sr / 2)); return signal.lfilter(b, a, x)
def hp(x, fc): b, a = signal.butter(2, fc / (sr / 2), "high"); return signal.lfilter(b, a, x)
def env(n, a, d): t = np.arange(n) / sr; return np.minimum(t / a, 1) * np.exp(-t / d)
def sfx_pop():
    n = int(0.12 * sr); t = np.arange(n) / sr; f = 420 + 700 * t / 0.12
    return np.sin(2 * np.pi * np.cumsum(f) / sr) * env(n, 0.003, 0.04) * 0.9
def sfx_whoosh():
    n = int(0.55 * sr); x = rng.standard_normal(n); x = lp(hp(x, 300), 3500); t = np.linspace(0, 1, n)
    return x * np.sin(np.pi * t) ** 2 * 0.25
def sfx_pour(d=2.4):
    n = int(d * sr); x = rng.standard_normal(n); x = hp(lp(x, 3200), 700); t = np.arange(n) / sr
    return x * (0.6 + 0.4 * np.sin(t * 23)) * np.minimum(t / 0.15, 1) * np.minimum((d - t) / 0.3, 1) * 0.22
def sfx_snip():
    out = np.zeros(int(0.2 * sr))
    for o in (0.0, 0.07):
        n = int(0.04 * sr); x = hp(rng.standard_normal(n), 2500) * env(n, 0.001, 0.012); s = int(o * sr); out[s:s + n] += x
    return out * 0.7
def sfx_ding():
    n = int(1.0 * sr); t = np.arange(n) / sr
    return (np.sin(2 * np.pi * 988 * t) + 0.5 * np.sin(2 * np.pi * 1480 * t) + 0.25 * np.sin(2 * np.pi * 1976 * t)) * env(n, 0.004, 0.25) * 0.35
def sfx_thud():
    n = int(0.25 * sr); t = np.arange(n) / sr; return np.sin(2 * np.pi * (110 - 50 * t / 0.25) * t) * env(n, 0.002, 0.07) * 0.9
def sfx_sparkle():
    out = np.zeros(int(1.0 * sr))
    for k, f in enumerate((1318, 1568, 1976, 2349, 2637)):
        n = int(0.4 * sr); t = np.arange(n) / sr; s = int(k * 0.07 * sr); out[s:s + n] += np.sin(2 * np.pi * f * t) * env(n, 0.002, 0.1) * 0.25
    return out
def sfx_grow():
    n = int(1.8 * sr); t = np.arange(n) / sr; f = 260 + 520 * (t / 1.8) ** 1.5
    return np.sin(2 * np.pi * np.cumsum(f) / sr) * np.sin(np.pi * t / 1.8) ** 2 * 0.22
def sfx_coin():
    out = np.zeros(int(0.5 * sr))
    for o, f in ((0.0, 1568), (0.07, 2093)):
        n = int(0.3 * sr); t = np.arange(n) / sr; s0 = int(o * sr); out[s0:s0 + n] += np.sin(2 * np.pi * f * t) * env(n, 0.002, 0.09) * 0.3
    return out
def sfx_buzz():
    n = int(0.45 * sr); t = np.arange(n) / sr; x = signal.sawtooth(2 * np.pi * 95 * t) * 0.5 + signal.square(2 * np.pi * 61 * t) * 0.3
    return lp(x, 900) * np.minimum(t / 0.01, 1) * np.exp(-t / 0.25) * 0.5
def sfx_zap():
    n = int(0.22 * sr); t = np.arange(n) / sr; x = hp(rng.standard_normal(n), 1500) * np.exp(-t / 0.05) * (0.6 + 0.4 * np.sign(np.sin(t * 900)))
    return x * 0.45
def sfx_riser():
    n = int(1.0 * sr); t = np.arange(n) / sr; f = 200 + 900 * (t / 1.0) ** 2
    return np.sin(2 * np.pi * np.cumsum(f) / sr) * (t / 1.0) ** 2 * 0.2
BANK = dict(zap=sfx_zap, riser=sfx_riser, coin=sfx_coin, buzz=sfx_buzz, pop=sfx_pop, whoosh=sfx_whoosh, pour=sfx_pour, snip=sfx_snip, ding=sfx_ding, thud=sfx_thud, sparkle=sfx_sparkle, grow=sfx_grow)
voice = np.zeros(N); fx = np.zeros(N)
for i, s in enumerate(shots):
    a, r = sf.read(os.path.join(D, f"vo_{i:02d}.wav")); assert r == sr
    st = int((s["start"] + 0.15) * sr); voice[st:st + len(a)] += a
def put(t, name):
    x = BANK[name](); st = int(t * sr); seg = x[: N - st]; fx[st:st + len(seg)] += seg
for s in shots:
    for lt, name in SFX.get(s["id"], []): put(s["start"] + lt, name)
    for L in LABELS.get(s["id"], []): put(s["start"] + L[4] + 0.02, "pop")
# voice polish: high-pass, gentle compression
voice = hp(voice, 70); thr = 0.25; voice = np.where(np.abs(voice) > thr, np.sign(voice) * (thr + (np.abs(voice) - thr) * 0.45), voice)
# music: warm pad + plucks
def hz(m): return 440 * 2 ** ((m - 69) / 12)
import zlib
PROGS = [[[48, 55, 59, 64], [45, 52, 57, 60], [41, 48, 52, 57], [43, 50, 55, 59]],
         [[50, 57, 62, 65], [46, 53, 58, 62], [43, 50, 55, 58], [45, 52, 57, 61]],
         [[45, 52, 57, 60], [41, 48, 53, 57], [48, 55, 60, 64], [43, 50, 55, 59]],
         [[52, 59, 64, 67], [48, 55, 60, 64], [45, 52, 57, 60], [47, 54, 59, 63]]]
BPMS = [84, 92, 78, 98]
_ms = int(os.environ.get("MUSIC_SEED", zlib.crc32(os.path.basename(D).encode()) % 4)) if os.path.basename(D) not in ("rabbit", "guinea", "plant", "robux", "battery", "sleep") else 0
prog = PROGS[_ms]; BPM = BPMS[_ms]
music = np.zeros(N); bar = 4 * 60 / BPM; t = np.arange(N) / sr
for b in range(int(total / bar) + 2):
    ch = prog[b % 4]; s0 = b * bar
    for m in ch:
        for det in (-0.6, 0.6):
            f = hz(m) * (1 + det / 600); seg = np.arange(int(bar * 1.3 * sr)) / sr
            w = np.sin(2 * np.pi * f * seg) * np.minimum(seg / 0.5, 1) * np.minimum((bar * 1.3 - seg) / 0.8, 1)
            st = int(s0 * sr); w = w[: max(0, N - st)]; music[st:st + len(w)] += w * 0.06
def pluck(f, dur, amp):
    n = int(dur * sr); p = int(sr / f); buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n): out[i] = buf[i % p]; buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * 0.996
    return out * amp
cache = {}; e = 60 / BPM / 2; k = 0; tt = 0.0; pat = [0, 2, 1, 3, 2, 1, 3, 2]
while tt < total:
    ch = prog[(k // 8) % 4]; m = ch[pat[k % 8]] + 24
    if m not in cache: cache[m] = pluck(hz(m), 1.0, 0.5)
    st = int(tt * sr); seg = cache[m][: N - st]; music[st:st + len(seg)] += seg * 0.5; tt += e; k += 1
# reverb on music
ir = rng.standard_normal(int(1.4 * sr)) * np.exp(-np.arange(int(1.4 * sr)) / (0.4 * sr)); ir = lp(ir, 5000)
music = 0.65 * music + 0.35 * signal.fftconvolve(music, ir / np.sum(np.abs(ir)) * 3, mode="full")[:N]
music /= np.max(np.abs(music)) + 1e-9
# sidechain duck
ve = lp(np.abs(voice), 6); ve = np.clip(ve / (np.percentile(ve, 98) + 1e-9), 0, 1)
fade = np.ones(N); fl = int(1.8 * sr); fade[end - fl:end] = np.linspace(1, 0, fl); fade[end:] = 0
mix = voice * 1.0 + fx * 0.9 + music * 0.17 * (1 - 0.65 * ve) * fade
mix = np.tanh(mix * 1.1)[:end]; mix /= max(1.0, np.max(np.abs(mix)) / 0.95)
sf.write(os.path.join(D, "mix.wav"), mix, sr); print("audio ok", total)
