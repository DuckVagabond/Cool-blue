"""Estimate per-word timings of a TTS line from its audio: detect pauses (silence gaps) to anchor punctuation, spread words by syllable weight."""
import re, numpy as np
def syll(w):
    w = re.sub(r"[^a-z]", "", w.lower()); n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and n > 1 and not w.endswith("le"): n -= 1
    return max(1, n)
def word_times(text, a, sr, wlen=None):
    toks = text.split(); n = len(a); dur = n / sr
    env = np.convolve(np.abs(a), np.ones(int(0.012 * sr)) / int(0.012 * sr), "same"); thr = 0.08 * env.max()
    sil = env < thr; gaps = []; i = 0; mg = int(0.045 * sr)
    while i < n:
        if sil[i]:
            j = i
            while j < n and sil[j]: j += 1
            if j - i >= mg and i > 0.1 * sr and j < n - 0.1 * sr: gaps.append((i / sr, j / sr))
            i = j
        else: i += 1
    bounds = [k for k, t in enumerate(toks[:-1]) if t[-1] in ",.!?;:"]
    base = wlen if wlen else [syll(t) + 0.4 for t in toks]
    wts = [w + (0.25 if t[-1] in ",.!?;:" else 0) for w, t in zip(base, toks)]; tw = sum(wts)
    cum = np.cumsum(wts)
    segs = []; s0 = 0.0; k0 = 0; used = set()
    for b in bounds:
        exp = dur * cum[b] / tw; best = None
        for gi, g in enumerate(gaps):
            if gi in used: continue
            sc = abs((g[0] + g[1]) / 2 - exp) - 0.3 * (g[1] - g[0])
            if abs((g[0] + g[1]) / 2 - exp) < 0.6 and (best is None or sc < best[0]): best = (sc, gi)
        if best is None: g = (exp - 0.03, exp + 0.03)
        else: used.add(best[1]); g = gaps[best[1]]
        if g[0] <= s0 + 0.05: g = (s0 + 0.1, s0 + 0.16)
        segs.append((k0, b + 1, s0, g[0])); s0 = g[1]; k0 = b + 1
    segs.append((k0, len(toks), s0, dur))
    out = []
    for k0, k1, s0, s1 in segs:
        ws = list(base[k0:k1]); tot = sum(ws); acc = 0.0
        for t, w in zip(toks[k0:k1], ws):
            out.append([t, s0 + (s1 - s0) * acc / tot, s0 + (s1 - s0) * (acc + w) / tot]); acc += w
    return out
