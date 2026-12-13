"""Higher-quality drawing helpers: gradients, soft shadows, film grain, vignette, spring animation, nicer labels/captions."""
import numpy as np
from common import *

def mix(a, b, t):
    t = clamp(t); return tuple(a[i] + (b[i] - a[i]) * t for i in range(4))
def lingrad(x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, c in stops: g.add_color_stop_rgba(o, *c)
    return g
def fill_grad(ctx, g, lw=5, stroke=INK):
    (ctx.set_source_rgba(*g) if isinstance(g, tuple) else ctx.set_source(g)); ctx.fill_preserve(); ctx.set_line_width(lw); ctx.set_source_rgba(*stroke); ctx.stroke()
def shadow(ctx, cx, cy, rx, ry, a=0.28):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(rx, ry)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1); g.add_color_stop_rgba(0, 0, 0, 0, a); g.add_color_stop_rgba(0.6, 0, 0, 0, a * 0.5); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(g); ctx.new_path(); ctx.arc(0, 0, 1, 0, 6.3); ctx.fill(); ctx.restore()
def spring(u, f=13.0, d=7.0):
    if u <= 0: return 0.0
    if u >= 1.4: return 1.0
    return 1 - math.exp(-d * u) * math.cos(f * u)
def angdiff(a, b):
    d = (b - a + math.pi) % (2 * math.pi) - math.pi; return d

_grain = None
def _make_grain():
    rng = np.random.default_rng(3); gw, gh = W + 240, H + 240
    n = rng.random((gh, gw)); a = np.zeros((gh, gw, 4), np.uint8)
    white = n > 0.5; v = np.where(white, 255, 0).astype(np.uint8); al = 9
    pm = (v.astype(np.uint16) * al // 255).astype(np.uint8)       # premultiplied
    a[..., 0] = pm; a[..., 1] = pm; a[..., 2] = pm; a[..., 3] = al
    buf = bytearray(a.tobytes())
    return cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, gw, gh, gw * 4), buf
def grain(ctx, frame_no):
    global _grain
    if _grain is None: _grain = _make_grain()
    r = np.random.default_rng(frame_no // 3); ox, oy = int(r.integers(0, 240)), int(r.integers(0, 240))
    ctx.save(); ctx.set_source_surface(_grain[0], -ox, -oy); ctx.rectangle(0, 0, W, H); ctx.fill(); ctx.restore()
def vignette(ctx, strength=0.32):
    g = cairo.RadialGradient(W / 2, H / 2 - 80, 380, W / 2, H / 2 - 80, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.05, 0.03, 0.02, strength)
    ctx.set_source(g); ctx.rectangle(0, 0, W, H); ctx.fill()

def label2(ctx, s, x, y, col, age, size=58, rot=-0.05):
    if age < 0: return
    k = max(0.001, spring(age / 0.55)); wob = rot * (1 + 0.5 * math.exp(-5 * age) * math.cos(16 * age))
    ctx.save(); ctx.translate(x, y); ctx.rotate(wob); ctx.scale(k, k)
    ctx.save(); ctx.translate(5, 9); text(ctx, s, 0, 0, size, (0, 0, 0, 0.25), stroke=(0, 0, 0, 0.25), sw=18, ink=False); ctx.restore()
    text(ctx, s, 0, 0, size, hexc(col), sw=11)
    ctx.restore()

KEYS = set("drowning mistake stop brown mushy drainage trim bright dry drains weeks new green habits less light love killing finger".split())
def caption2(ctx, shot, lt):
    for st, en, s in caption_chunks(shot):
        if st <= lt < en:
            k = 0.8 + 0.2 * spring((lt - st) / 0.22)
            key = any(w.strip(".,").lower() in KEYS for w in s.split())
            ctx.save(); ctx.translate(W / 2, 1390); ctx.scale(k, k)
            text(ctx, s, 4, 8, 70, (0, 0, 0, 0.3), stroke=(0, 0, 0, 0.3), sw=16, ink=False)
            text(ctx, s, 0, 0, 70, hexc("#ffd23f") if key else (1, 1, 1, 1), stroke=INK, sw=13, ink=False)
            ctx.restore()

def caption3(ctx, shot, lt, y=1390, size=72):
    """Karaoke captions from real word timings: up to 3 words shown, the spoken word pops in yellow."""
    ws = shot.get("words")
    if not ws: return caption2(ctx, shot, lt)
    off = VO_OFF; t = lt - off
    cur = None
    for i, (w, a, b) in enumerate(ws):
        if a <= t < b + 0.12: cur = i
    if cur is None: return
    # chunk: break at punctuation, max 3 words
    chunks = []; c = []
    for i, (w, a, b) in enumerate(ws):
        c.append(i)
        if len(c) == 3 or w[-1] in ",.!?;:": chunks.append(c); c = []
    if c: chunks.append(c)
    ch = next(c for c in chunks if cur in c)
    ctx.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    words = [ws[i][0].strip(".,!?;:").lower() for i in ch]; wd = [ctx.text_extents(w)[4] for w in words]; sp = size * 0.28
    tot0 = sum(wd) + sp * (len(words) - 1)
    if tot0 > 960:
        size = size * 960 / tot0; ctx.set_font_size(size); wd = [ctx.text_extents(w)[4] for w in words]; sp = size * 0.28
    total = sum(wd) + sp * (len(words) - 1); x = W / 2 - total / 2
    for i, w, wi in zip(ch, words, wd):
        act = i == cur; k = 1.0
        if act: k = 1.0 + 0.16 * math.exp(-12 * max(0, t - ws[i][1])) * 2 if t - ws[i][1] < 0.25 else 1.0
        ctx.save(); ctx.translate(x + wi / 2, y); ctx.scale(k, k)
        text(ctx, w, 3, 7, size, (0, 0, 0, 0.3), stroke=(0, 0, 0, 0.3), sw=16, ink=False)
        text(ctx, w, 0, 0, size, hexc("#ffd23f") if act else (1, 1, 1, 1), stroke=INK, sw=13, ink=False)
        ctx.restore(); x += wi + sp
