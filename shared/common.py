import json, math, random, subprocess, sys, os
import cairocffi as cairo
W, H, FPS = 1080, 1920, 30
VO_OFF = 0.15
# ---------- helpers ----------
def hexc(h, a=1.0):
    h = h.lstrip("#"); return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)
INK = hexc("#1d1d22")
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def backout(x):
    x = clamp(x); c = 1.9; return max(0.001, 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2)
def lerp(a, b, t): return a + (b - a) * t

def fs(ctx, fill, lw=5, stroke=INK):
    ctx.set_source_rgba(*fill); ctx.fill_preserve()
    ctx.set_line_width(lw); ctx.set_source_rgba(*stroke); ctx.stroke()
def rrect(ctx, x, y, w, h, r):
    ctx.new_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()
def ell(ctx, cx, cy, rx, ry):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(rx, ry); ctx.new_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()

def text(ctx, s, x, y, size, fill, stroke=(1, 1, 1, 1), sw=12, ink=True, weight=cairo.FONT_WEIGHT_BOLD):
    ctx.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, weight)
    ctx.set_font_size(size)
    xb, yb, tw, th, xa, ya = ctx.text_extents(s)
    ctx.new_path(); ctx.move_to(x - tw / 2 - xb, y + th / 2)
    ctx.text_path(s)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    if ink:
        ctx.set_line_width(sw + 6); ctx.set_source_rgba(*INK); ctx.stroke_preserve()
    ctx.set_line_width(sw); ctx.set_source_rgba(*stroke); ctx.stroke_preserve()
    ctx.set_source_rgba(*fill); ctx.fill()

def label(ctx, s, x, y, col, age, size=58, rot=-0.06):
    if age < 0: return
    k = backout(age / 0.35)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k, k)
    text(ctx, s, 0, 0, size, hexc(col), sw=10)
    ctx.restore()

def arrow(ctx, x1, y1, x2, y2, col, prog=1.0):
    x2 = lerp(x1, x2, prog); y2 = lerp(y1, y2, prog)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw, c in ((12, INK), (6, hexc(col))):
        ctx.set_line_width(lw); ctx.set_source_rgba(*c)
        ctx.new_path(); ctx.move_to(x1, y1); ctx.line_to(x2, y2); ctx.stroke()
        for (ax, ay, bx, by) in ((x2, y2, x1, y1), (x1, y1, x2, y2)):
            a = math.atan2(ay - by, ax - bx)
            ctx.new_path(); ctx.move_to(ax - 22 * math.cos(a - 0.5), ay - 22 * math.sin(a - 0.5))
            ctx.line_to(ax, ay); ctx.line_to(ax - 22 * math.cos(a + 0.5), ay - 22 * math.sin(a + 0.5)); ctx.stroke()

def zzz(ctx, x, y, t):
    for i in range(3):
        u = ((t * 0.6) + i / 3) % 1.0
        ctx.save(); ctx.translate(x + 40 * u + i * 6, y - 110 * u)
        text(ctx, "z", 0, 0, 34 + 16 * u, hexc("#5a7bd6", 1 - u), stroke=(1, 1, 1, 1 - u), sw=6, ink=False)
        ctx.restore()

def tag(ctx, s, age):
    if age < 0: return
    k = backout(age / 0.3)
    ctx.save(); ctx.translate(70, 150); ctx.scale(k, k)
    for ox in (0, 34):
        ctx.new_path(); ctx.move_to(ox, -24); ctx.line_to(ox + 34, 0); ctx.line_to(ox, 24); ctx.close_path(); fs(ctx, hexc("#ffd23f"), 5)
    ctx.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(58)
    tw = ctx.text_extents(s)[2]
    text(ctx, s, 95 + tw / 2, 0, 58, (1, 1, 1, 1), stroke=INK, sw=8, ink=False)
    ctx.restore()

def checkmark(ctx, x, y, age):
    if age < 0: return
    k = backout(age / 0.3)
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.new_path(); ctx.move_to(-22, 0); ctx.line_to(-6, 18); ctx.line_to(26, -22)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_line_width(20); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(11); ctx.set_source_rgba(*hexc("#3cc35a")); ctx.stroke()
    ctx.restore()

def cross(ctx, x, y, age):
    if age < 0: return
    k = backout(age / 0.3)
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(-40, -40); ctx.line_to(40, 40); ctx.move_to(40, -40); ctx.line_to(-40, 40)
    ctx.set_line_width(26); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(15); ctx.set_source_rgba(*hexc("#e8382f")); ctx.stroke()
    ctx.restore()

# ---------- captions ----------
def caption_chunks(shot):
    words = shot["text"].split()
    wts = [len(w.strip(".,!?")) + 2 + (4 if w[-1] in ".,!?" else 0) for w in words]
    tot = sum(wts); acc = 0; times = []
    for w in wts:
        times.append(VO_OFF + shot["vod"] * acc / tot); acc += w
    chunks = []; i = 0
    while i < len(words):
        j = i + 1
        if words[i][-1] not in ".,!?" and j < len(words) and len(words[i]) + len(words[j]) < 14: j += 1
        chunks.append((times[i], " ".join(words[i:j]).strip(".,!?").lower()))
        i = j
    out = []
    for k, (st, s) in enumerate(chunks):
        en = chunks[k + 1][0] if k + 1 < len(chunks) else VO_OFF + shot["vod"] + 0.25
        out.append((st, en, s))
    return out

def caption(ctx, shot, lt):
    for st, en, s in caption_chunks(shot):
        if st <= lt < en:
            k = 0.85 + 0.15 * backout((lt - st) / 0.15)
            ctx.save(); ctx.translate(W / 2, 1390); ctx.scale(k, k)
            text(ctx, s, 0, 0, 66, (1, 1, 1, 1), stroke=INK, sw=12, ink=False)
            ctx.restore()

