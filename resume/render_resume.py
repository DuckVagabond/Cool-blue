import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "shared")); sys.path.insert(0, HERE)
os.environ.setdefault("VIDEO_DIR", HERE)
import kit
from kit import *
from script import LABELS, BADGES
D = HERE; shots, TOTAL = load(D)
RED, GREEN, GOLD = C("#ff4f5e"), C("#2fcf6a"), C("#ffd23f")

def bg(ctx, good):
    top, bot = (C("#16324a"), C("#0b1b2c")) if not good else (C("#124a3c"), C("#0a2a24"))
    ctx.set_source(lingrad(0, 0, 0, H, [(0, top), (1, bot)])); ctx.paint()
    ctx.new_path(); ctx.rectangle(0, 1180, W, 740); ctx.set_source(lingrad(0, 1180, 0, H, [(0, C("#6b4a2a")), (1, C("#3a2614"))])); ctx.fill()
    ctx.new_path(); ctx.rectangle(0, 1176, W, 8); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()

def bars(ctx, x, y, w, rows, seed, col=(0.62, 0.66, 0.74, 1), gap=26, h=11, full=False, hl=None):
    r = random.Random(seed)
    for k in range(rows):
        ww = w * (1.0 if full else r.uniform(0.55, 1.0)); c = col
        if hl and k in hl: c = hl[k]
        ctx.new_path(); rrect(ctx, x, y + k * gap, ww, h, 5); ctx.set_source_rgba(*c); ctx.fill()

def paper(ctx, cx, cy, w, h, rot=0, rows=10, seed=1, tidy=False, hl=None, k=1.0, title=True):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(max(k, .001), max(k, .001))
    shadow(ctx, 8, h / 2 + 10, w * 0.55, 26, 0.35)
    ctx.new_path(); rrect(ctx, -w / 2, -h / 2, w, h, 10); fill_grad(ctx, lingrad(0, -h / 2, 0, h / 2, [(0, (1, 1, 1, 1)), (1, C("#e4e8f0"))]), 5)
    if title:
        ctx.new_path(); rrect(ctx, -w / 2 + 28, -h / 2 + 28, w * 0.45, 20, 6); ctx.set_source_rgba(*C("#2a2d3a")); ctx.fill()
        ctx.new_path(); ctx.arc(w / 2 - 60, -h / 2 + 56, 26, 0, 6.3); ctx.set_source_rgba(*C("#9aa8c8")); ctx.fill()
    bars(ctx, -w / 2 + 28, -h / 2 + 100, w - 56, rows, seed, full=tidy, gap=int((h - 130) / max(rows, 1)) if rows else 26, hl=hl)
    ctx.restore()

def stamp(ctx, cx, cy, txt, col, lt, t0, rot=-0.2, size=84):
    u = (lt - t0) / 0.22
    if u <= 0: return
    k = 1 + 2.2 * max(0, 1 - u) ** 2; a = min(1, u * 2)
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(k, k)
    ctx.new_path(); rrect(ctx, -250, -72, 500, 144, 18); ctx.set_source_rgba(*col[:3], 0.12 * a); ctx.fill(); ctx.set_line_width(12); ctx.set_source_rgba(*col[:3], a); ctx.stroke()
    text(ctx, txt, 0, 0, size, (*col[:3], a), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()

def timer(ctx, x, y, left, lt):
    ctx.save(); ctx.translate(x, y); ctx.new_path(); ctx.arc(0, 0, 70, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.stroke()
    f = clamp(left / 6.0); ctx.new_path(); ctx.arc(0, 0, 56, -math.pi / 2, -math.pi / 2 + 6.2832 * f); ctx.set_line_width(14); ctx.set_source_rgba(*(RED if left < 2.5 else C("#ffb02e"))); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    text(ctx, "%d" % math.ceil(max(left, 0)), 0, 2, 56, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()

def check(ctx, x, y, s, k):
    k = max(spring(k), .001); ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.new_path(); ctx.arc(0, 0, s, 0, 6.3); fill_grad(ctx, C("#2fcf6a"), 6)
    ctx.new_path(); ctx.move_to(-s * .45, 0); ctx.line_to(-s * .1, s * .35); ctx.line_to(s * .5, -s * .35); ctx.set_line_width(s * .22); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke(); ctx.restore()

def bigtext(ctx, lines, lt, y0, hold):
    a = 1 - ease((lt - hold) / 0.4)
    if a <= 0: return
    ctx.save(); ctx.push_group()
    for j, (s, y, sz, col) in enumerate(lines):
        k = 0.4 + 0.6 * spring((lt + 0.4 - 0.12 * j) / 0.45)
        ctx.save(); ctx.translate(W / 2, y); ctx.scale(k, k); text(ctx, s, 5, 9, sz, (0, 0, 0, .3), stroke=(0, 0, 0, .3), sw=18, ink=False); text(ctx, s, 0, 0, sz, col, stroke=INK, sw=15, ink=False); ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()

def frame(ctx, i, lt, fno=0):
    s = shots[i]; sid = s["id"]; g = s["start"] + lt; good = sid in ("one", "num", "match", "result")
    bg(ctx, good)
    z = 1.0 + 0.05 * max(0, 1 - lt / 0.2) ** 2; ctx.save(); ctx.translate(W / 2, 900); ctx.scale(z, z); ctx.translate(-W / 2, -900)
    wob = 4 * math.sin(g * 1.3)
    if sid in ("hook", "end"):
        paper(ctx, 540, 900, 560, 740, -0.02, rows=11, seed=4)
        timer(ctx, 540, 600, 6 - min(lt, 6) * (6 / 2.4) if True else 6, lt) if False else timer(ctx, 540, 560, max(0, 6 - lt * 2.5), lt)
        stamp(ctx, 540, 900, "REJECTED", RED, lt, 2.5 if sid == "hook" else 2.6)
    elif sid == "long":
        for j in (1, 0): paper(ctx, 540 + 26 * (1 - 2 * j) * 0, 860 + 40 * j - 20, 600, 760, -0.02 + 0.03 * j, rows=14, seed=6 + j)
        ctx.new_path(); ctx.move_to(240, 1220); ctx.line_to(840, 1220)
        stamp(ctx, 540, 900, "TOO LONG", RED, lt, 1.0, size=76)
    elif sid == "duties":
        paper(ctx, 540, 900, 600, 740, 0.01, rows=0, seed=2)
        for j, tx in enumerate(("Responsible for emails", "Helped the team", "Worked on projects", "Did many tasks")):
            k = spring((lt - 0.3 - 0.35 * j) / 0.4); ctx.save(); ctx.translate(540, 700 + j * 90); ctx.scale(max(k, .001), max(k, .001)); text(ctx, "• " + tx, 0, 0, 34, C("#3a3f55"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
        if lt > 1.8:
            k = spring((lt - 1.8) / 0.4); ctx.save(); ctx.translate(540, 1080); ctx.scale(max(k, .001), max(k, .001)); text(ctx, "zzz...", 0, 0, 60, C("#9aa8c8"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
    elif sid == "same":
        paper(ctx, 200, 1000, 260, 340, -0.08, rows=6, seed=9, title=False)
        for j in range(4):
            u = ease((lt - 0.3 - j * 0.3) / 0.6); cx = lerp(200, 700 + 0 * j, u); cy = lerp(1000, 640 + j * 150, u)
            ctx.save(); ctx.translate(cx, cy); ctx.scale(0.35 + 0.15 * (1 - u), 0.35 + 0.15 * (1 - u)); ctx.new_path(); rrect(ctx, -130, -170, 260, 340, 8); fill_grad(ctx, (1, 1, 1, 1), 5); ctx.restore()
            ctx.new_path(); rrect(ctx, 760, 590 + j * 150, 230, 100, 16); ctx.set_source_rgba(*C(["#4a6cf0", "#e86a4a", "#4ac08a", "#b04af0"][j])); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(*INK); ctx.stroke()
            text(ctx, "Company " + "ABCD"[j], 875, 640 + j * 150, 30, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
            if lt > 1.5 + j * 0.25:
                k = spring((lt - 1.5 - j * 0.25) / 0.3); ctx.save(); ctx.translate(950, 595 + j * 150); ctx.scale(max(k, .001), max(k, .001)); ctx.new_path(); ctx.arc(0, 0, 24, 0, 6.3); fill_grad(ctx, RED, 4); ctx.new_path(); ctx.move_to(-10, -10); ctx.line_to(10, 10); ctx.move_to(10, -10); ctx.line_to(-10, 10); ctx.set_line_width(7); ctx.set_source_rgba(1, 1, 1, 1); ctx.stroke(); ctx.restore()
    elif sid == "one":
        paper(ctx, 540, 900, 600, 760, 0, rows=11, seed=3, tidy=True, k=spring(lt / 0.5))
        check(ctx, 820, 600, 64, (lt - 0.9) / 0.5)
    elif sid == "num":
        paper(ctx, 540, 900, 640, 760, 0, rows=7, seed=5, tidy=True)
        n = int(30 * ease((lt - 0.7) / 1.1)); k = spring((lt - 0.3) / 0.4)
        ctx.save(); ctx.translate(540, 780); ctx.scale(max(k, .001), max(k, .001)); text(ctx, "Increased sales by", 0, 0, 40, C("#3a3f55"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
        ctx.save(); ctx.translate(540, 920); sc = 1 + 0.08 * math.sin(g * 6) * (lt > 1.8); ctx.scale(sc, sc); text(ctx, "%d%%" % n, 0, 0, 170, C("#1fa85a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
        ctx.new_path(); rrect(ctx, 260, 1060, 520, 28, 14); ctx.set_source_rgba(*C("#d0d4de")); ctx.fill(); ctx.new_path(); rrect(ctx, 260, 1060, max(28, 520 * n / 30), 28, 14); ctx.set_source_rgba(*GREEN); ctx.fill()
    elif sid == "match":
        paper(ctx, 290, 900, 420, 640, 0, rows=0, seed=1, title=False)
        ctx.new_path(); rrect(ctx, 80, 590, 150, 18, 6); ctx.set_source_rgba(*C("#2a2d3a")); ctx.fill()
        words = ("Excel", "Teamwork", "Sales", "Reports")
        for j, wd in enumerate(words):
            y = 690 + j * 110; k = spring((lt - 0.3 - j * 0.25) / 0.35)
            ctx.save(); ctx.translate(290, y); ctx.scale(max(k, .001), max(k, .001)); ctx.new_path(); rrect(ctx, -150, -34, 300, 68, 14); ctx.set_source_rgba(*C("#ffe680")); ctx.fill(); text(ctx, wd, 0, 2, 38, C("#3a3f55"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
        paper(ctx, 790, 900, 400, 640, 0, rows=0, seed=1, title=False)
        for j, wd in enumerate(words):
            y = 690 + j * 110; u = ease((lt - 1.0 - j * 0.3) / 0.4)
            ctx.new_path(); ctx.move_to(450, y); ctx.line_to(lerp(450, 620, u), y); ctx.set_line_width(7); ctx.set_source_rgba(*GREEN); ctx.stroke()
            ctx.save(); ctx.translate(790, y); ctx.scale(max(u, .001), max(u, .001)); ctx.new_path(); rrect(ctx, -150, -34, 300, 68, 14); ctx.set_source_rgba(*C("#8ff0b0")); ctx.fill(); text(ctx, wd, 0, 2, 38, C("#1d5a3a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
    elif sid == "result":
        paper(ctx, 330, 940, 420, 580, -0.05, rows=8, seed=3, tidy=True)
        check(ctx, 480, 700, 52, (lt - 0.3) / 0.5)
        k = spring((lt - 0.7) / 0.5); ctx.save(); ctx.translate(730, 860 + 6 * math.sin(g * 3)); ctx.scale(max(k, .001), max(k, .001)); ctx.new_path(); rrect(ctx, -240, -130, 480, 260, 24); fill_grad(ctx, lingrad(0, -130, 0, 130, [(0, (1, 1, 1, 1)), (1, C("#dde6f5"))]), 6)
        ctx.new_path(); rrect(ctx, -240, -130, 480, 64, 24); ctx.set_source_rgba(*C("#2a86d1")); ctx.fill(); text(ctx, "INTERVIEW", 0, -97, 36, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
        text(ctx, "Monday 10:00", 0, -10, 38, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False); text(ctx, "You're invited!", 0, 60, 34, C("#1fa85a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
        for q in range(12): x = 120 + (q * 137) % 860; y = 620 + (q * 91) % 600; r = 8 + q % 3 * 4; a = 0.5 + 0.4 * math.sin(g * 3 + q); ctx.new_path(); ctx.arc(x, y, r, 0, 6.3); ctx.set_source_rgba(1, 1, 0.6, a); ctx.fill()
    ctx.restore()
    for (txt, x, y, col, tt, size, rot) in LABELS.get(sid, []): label2(ctx, txt, x, y, col, lt - tt, size, rot)
    if sid == "hook": bigtext(ctx, [("Rejected in", 330, 90, (1, 1, 1, 1)), ("6 seconds", 440, 110, C("#ffd23f"))], lt, 330, 2.3)
    kit.overlay(ctx, shots, i, lt, fno, TOTAL, BADGES_)
BADGES_ = {k: v for k, v in BADGES.items()}
if __name__ == "__main__": kit.main(D, shots, frame); print("total", round(TOTAL, 2))
