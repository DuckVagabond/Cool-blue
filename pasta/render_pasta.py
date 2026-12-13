import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "shared")); sys.path.insert(0, HERE)
os.environ.setdefault("VIDEO_DIR", HERE)
import kit
from kit import *
from script import LABELS, BADGES
D = HERE; shots, TOTAL = load(D)
RED, GREEN, GOLD = C("#ff4f5e"), C("#2fcf6a"), C("#ffd23f")
TASTE = dict(hook=0.2, salt=0.2, oil=0.2, rinse=0.1, fix1=0.6, fix2=0.8, fix3=0.95, result=1.0, end=0.2)
def taste_at(i, lt):
    sid = shots[i]["id"]; pv = TASTE[shots[i - 1]["id"]] if i > 0 else TASTE[sid]; return lerp(pv, TASTE[sid], ease(lt / 1.0))

def bg(ctx, good):
    top, bot = (C("#f6d8b0"), C("#e8b888")) if not good else (C("#ffe8b8"), C("#ffd090"))
    ctx.set_source(lingrad(0, 0, 0, 1300, [(0, top), (1, bot)])); ctx.paint()
    for q in range(5):
        x = 120 + q * 210; ctx.new_path(); rrect(ctx, x, 480, 170, 120, 10); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill()
    ctx.new_path(); ctx.rectangle(0, 1240, W, H - 1240); ctx.set_source(lingrad(0, 1240, 0, H, [(0, C("#8a5a34")), (1, C("#5a3a20"))])); ctx.fill()
    ctx.new_path(); ctx.rectangle(0, 1236, W, 10); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()

def noodles(ctx, x0, y0, x1, y1, t, col, seed=1, n=16):
    r = random.Random(seed); ctx.save(); ctx.new_path(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
    for k in range(n):
        yy = y0 + 20 + r.uniform(0, y1 - y0 - 40); ph = r.uniform(0, 6.3); amp = r.uniform(14, 30); fr = r.uniform(0.02, 0.04)
        for ww, c in ((16, INK), (11, col)):
            ctx.new_path()
            for xx in range(int(x0) - 10, int(x1) + 10, 8):
                py = yy + amp * math.sin(xx * fr + ph + t * 1.5); (ctx.move_to if xx == int(x0) - 10 else ctx.line_to)(xx, py)
            ctx.set_line_width(ww); ctx.set_source_rgba(*c); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()

def pot(ctx, cx, cy, t, ncol, wcol=None, bub=True, shake=0.0):
    w, h = 560, 460; x0, y0 = cx - w / 2, cy - h / 2
    shadow(ctx, cx, y0 + h + 30, 330, 30, 0.35)
    for sg in (-1, 1): ctx.new_path(); rrect(ctx, cx + sg * (w / 2 - 6) - (0 if sg > 0 else 80), cy - 90, 86, 34, 16); fill_grad(ctx, C("#2a2d3a"), 5)
    ctx.new_path(); rrect(ctx, x0, y0, w, h, 34); fill_grad(ctx, lingrad(x0, 0, x0 + w, 0, [(0, C("#9aa2b4")), (0.35, C("#e6eaf4")), (1, C("#7a8298"))]), 7)
    wx0, wy0, wx1, wy1 = x0 + 26, y0 + 90, x0 + w - 26, y0 + h - 30
    ctx.new_path(); rrect(ctx, wx0, wy0, wx1 - wx0, wy1 - wy0, 22); ctx.set_source(lingrad(0, wy0, 0, wy1, [(0, wcol or C("#a8dcff")), (1, mix(wcol or C("#a8dcff"), C("#2a6aa0"), 0.4))])); ctx.fill_preserve(); ctx.set_line_width(4); ctx.set_source_rgba(*INK); ctx.stroke()
    noodles(ctx, wx0 + 6, wy0 + 16, wx1 - 6, wy1 - 8, t, ncol)
    if bub:
        for q in range(9):
            u = (t * 0.7 + q / 9) % 1; bx = wx0 + 30 + (q * 61) % (wx1 - wx0 - 60); by = wy1 - u * (wy1 - wy0); ctx.new_path(); ctx.arc(bx, by, 6 + q % 3 * 3, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - u)); ctx.fill()
    ctx.new_path(); rrect(ctx, x0 + 8, y0 + 8, w - 16, 70, 24); ctx.set_source_rgba(1, 1, 1, 0.12); ctx.fill()
    return wy0

def flame(ctx, cx, y, t):
    for k in range(7):
        x = cx - 210 + k * 70; hgt = 60 + 22 * math.sin(t * 9 + k * 1.7)
        ctx.new_path(); ctx.move_to(x - 24, y); ctx.curve_to(x - 18, y - hgt * .7, x + 4, y - hgt * .6, x, y - hgt); ctx.curve_to(x + 12, y - hgt * .6, x + 26, y - hgt * .5, x + 24, y); ctx.close_path()
        ctx.set_source(lingrad(0, y - hgt, 0, y, [(0, C("#ffd23f")), (1, C("#ff6a2e"))])); ctx.fill()

def shaker(ctx, x, y, rot, scale=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(scale, scale)
    ctx.new_path(); rrect(ctx, -50, -50, 100, 130, 22); fill_grad(ctx, lingrad(-50, 0, 50, 0, [(0, C("#d8e4f4")), (0.5, (1, 1, 1, 1)), (1, C("#b0c0d8"))]), 5)
    ctx.new_path(); rrect(ctx, -52, -88, 104, 44, 16); fill_grad(ctx, C("#9aa2b4"), 5)
    for k in range(3): ctx.new_path(); ctx.arc(-24 + k * 24, -66, 5, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill()
    text(ctx, "SALT", 0, 20, 28, C("#3a4a6a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()

def grains(ctx, x0, y0, y1, t, n, spread=60):
    for q in range(n):
        u = (t * 1.6 + q / n) % 1; ctx.new_path(); ctx.arc(x0 + ((q * 37) % spread) - spread / 2, lerp(y0, y1, u), 5, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); ctx.set_line_width(2); ctx.set_source_rgba(*INK); ctx.stroke()

def check_x(ctx, x, y, ok, k):
    k = max(spring(k), .001); ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.new_path(); ctx.arc(0, 0, 46, 0, 6.3); fill_grad(ctx, GREEN if ok else RED, 5); ctx.set_line_width(11); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.new_path()
    if ok: ctx.move_to(-20, 2); ctx.line_to(-6, 16); ctx.line_to(22, -14)
    else: ctx.move_to(-16, -16); ctx.line_to(16, 16); ctx.move_to(16, -16); ctx.line_to(-16, 16)
    ctx.stroke(); ctx.restore()

def frame(ctx, i, lt, fno=0):
    s = shots[i]; sid = s["id"]; g = s["start"] + lt; good = sid in ("fix1", "fix2", "fix3", "result")
    bg(ctx, good)
    z = 1.15 + 0.05 * max(0, 1 - lt / 0.2) ** 2; ctx.save(); ctx.translate(W / 2, 950); ctx.scale(z, z); ctx.translate(-W / 2, -950)
    CX, CY = 540, 930; pale, nice = C("#d9d3c0"), C("#ffd36a")
    if sid in ("hook", "end", "salt", "oil"):
        flame(ctx, CX, 1190, g); pot(ctx, CX, CY, g, pale)
        if sid == "salt":
            sh = spring((lt - 0.2) / 0.5); shaker(ctx, 800, lerp(400, 540, min(sh, 1)), 2.4 - 0.5 * math.sin(lt * 4) , 1.0); 
            if lt > 0.8: grains(ctx, 700, 560, 800, lt, 2, 10)
        if sid == "oil":
            k = spring((lt - 0.2) / 0.5); ctx.save(); ctx.translate(800, lerp(300, 520, min(k, 1))); ctx.rotate(2.3); ctx.new_path(); rrect(ctx, -46, -90, 92, 190, 24); fill_grad(ctx, lingrad(-46, 0, 46, 0, [(0, C("#e8b830")), (1, C("#ffe680"))]), 5); ctx.new_path(); rrect(ctx, -18, -140, 36, 56, 10); fill_grad(ctx, C("#2a2d3a"), 5); ctx.restore()
            if lt > 0.6:
                ctx.new_path(); ctx.move_to(690, 640); ctx.line_to(690, 790); ctx.set_line_width(12); ctx.set_source_rgba(*C("#ffcf30")); ctx.stroke()
                for q in range(6):
                    ctx.new_path(); ctx.arc(330 + q * 70 + 8 * math.sin(g * 2 + q), 800, 22 + (q % 2) * 6, 0, 6.3); ctx.set_source_rgba(1, 0.82, 0.2, 0.9 * clamp((lt - 0.9 - q * 0.1) / 0.3)); ctx.fill()
            if lt > 1.6: check_x(ctx, 780, 1000, False, (lt - 1.6) / 0.4)
        if sid == "salt" and lt > 1.4: check_x(ctx, 780, 1000, False, (lt - 1.4) / 0.4)
    elif sid == "rinse":
        # sink with colander and tap
        ctx.new_path(); rrect(ctx, 200, 1000, 680, 220, 30); fill_grad(ctx, lingrad(0, 1000, 0, 1220, [(0, C("#b0b8c8")), (1, C("#7a8298"))]), 6)
        ctx.new_path(); ctx.move_to(340, 780); ctx.line_to(740, 780); ctx.line_to(690, 1020); ctx.line_to(390, 1020); ctx.close_path(); fill_grad(ctx, lingrad(0, 780, 0, 1020, [(0, C("#ffe9a8")), (1, C("#e8c060"))]), 6)
        noodles(ctx, 350, 790, 730, 880, g, pale, seed=3, n=6)
        for q in range(8): ctx.new_path(); ctx.arc(420 + q * 34, 940 + 20 * (q % 2), 7, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill()
        ctx.new_path(); ctx.rectangle(520, 470, 40, 220); ctx.arc(540, 470, 40, 0, 6.3); fill_grad(ctx, lingrad(520, 0, 560, 0, [(0, C("#9aa2b4")), (1, C("#e6eaf4"))]), 5)
        ctx.new_path(); ctx.rectangle(450, 690, 150, 34); fill_grad(ctx, C("#9aa2b4"), 5)
        for q in range(10):
            u = (g * 1.4 + q / 10) % 1; ctx.new_path(); ctx.arc(540 + 30 * math.sin(q), 730 + u * 80, 6, 0, 6.3); ctx.set_source_rgba(0.5, 0.8, 1, 0.9); ctx.fill()
        for q in range(14):
            u = (g * 0.9 + q / 14) % 1; ctx.new_path(); ctx.arc(480 + (q * 53) % 120 + 20 * math.sin(u * 6), 1030 + u * 190, 12 + q % 3 * 4, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.85 * (1 - u * 0.6)); ctx.fill()
        if lt > 1.5: check_x(ctx, 800, 820, False, (lt - 1.5) / 0.4)
    elif sid == "fix1":
        flame(ctx, CX, 1190, g); pot(ctx, CX, CY, g, nice, wcol=C("#b8e8ff"))
        k = spring((lt - 0.2) / 0.5); shaker(ctx, 540, lerp(280, 420, min(k, 1)), math.pi + 0.0 + 0.2 * math.sin(lt * 7), 1.2)
        if lt > 0.5: grains(ctx, 540, 510, 800, lt, 22, 90)
    elif sid == "fix2":
        flame(ctx, CX, 1190, g); pot(ctx, CX, CY, g, nice, wcol=C("#e8e0c8"))
        u = ease((lt - 0.8) / 0.8); ctx.save(); ctx.translate(lerp(980, 700, u), lerp(620, 800, u)); ctx.rotate(-0.3 * (1 - u)); ctx.new_path(); rrect(ctx, -70, -60, 140, 120, 18); fill_grad(ctx, C("#ff8a6a"), 5); ctx.new_path(); ctx.arc(76, -4, 34, -1.5, 1.5); ctx.set_line_width(14); ctx.set_source_rgba(*C("#ff8a6a")); ctx.stroke(); ctx.new_path(); rrect(ctx, -58, -48, 116, 26, 8); ctx.set_source_rgba(*C("#e8e0c8")); ctx.fill(); ctx.restore()
        ctx.save(); ctx.translate(200, 520); ctx.new_path(); ctx.arc(0, 0, 80, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*INK); ctx.stroke()
        f = clamp(1 - (lt - 0.2) / 2.2); ctx.new_path(); ctx.arc(0, 0, 62, -math.pi / 2, -math.pi / 2 + 6.283 * (0.9 * f + 0.1)); ctx.set_line_width(14); ctx.set_source_rgba(*C("#2a86d1")); ctx.stroke(); text(ctx, "-1:00", 0, 2, 34, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
    elif sid == "fix3":
        ctx.save(); ctx.translate(0, 0)
        shadow(ctx, 540, 1180, 380, 34, 0.35)
        ctx.new_path(); ctx.arc(540, 960, 300, 0, 6.3); fill_grad(ctx, lingrad(0, 660, 0, 1260, [(0, C("#6a6f80")), (1, C("#2a2d3a"))]), 7)
        ctx.new_path(); ctx.arc(540, 960, 262, 0, 6.3); ctx.set_source(lingrad(0, 700, 0, 1220, [(0, C("#f05a3a")), (1, C("#c0301a"))])); ctx.fill()
        ctx.save(); ctx.new_path(); ctx.arc(540, 960, 262, 0, 6.3); ctx.clip(); noodles(ctx, 280, 760, 800, 1160, g * 2, nice, seed=7, n=9); ctx.restore()
        ctx.new_path(); rrect(ctx, 790, 930, 260, 60, 30); fill_grad(ctx, C("#4a4f60"), 6); ctx.restore()
        u = ease((lt - 0.7) / 0.5); ctx.save(); ctx.translate(lerp(900, 700, u), lerp(480, 640, u)); ctx.rotate(0.5 * u); ctx.new_path(); ctx.arc(0, 0, 54, 0, 3.14); ctx.close_path(); fill_grad(ctx, C("#c0c6d8"), 5); ctx.new_path(); ctx.move_to(40, -10); ctx.line_to(240, -190); ctx.set_line_width(14); ctx.set_source_rgba(*C("#c0c6d8")); ctx.stroke(); ctx.restore()
        if lt > 1.1:
            for q in range(10): u2 = (lt * 1.5 + q / 10) % 1; ctx.new_path(); ctx.arc(660 + 12 * math.sin(q), 700 + u2 * 180, 6, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - u2)); ctx.fill()
    elif sid == "result":
        shadow(ctx, 540, 1180, 400, 36, 0.35)
        ctx.new_path(); ctx.arc(540, 960, 330, 0, 6.3); fill_grad(ctx, lingrad(0, 630, 0, 1290, [(0, (1, 1, 1, 1)), (1, C("#d8dce8"))]), 7)
        ctx.new_path(); ctx.arc(540, 960, 250, 0, 6.3); ctx.set_source_rgba(0.9, 0.92, 0.97, 1); ctx.fill()
        k = spring((lt - 0.2) / 0.6); ctx.save(); ctx.translate(540, 940); ctx.scale(max(k, .001), max(k, .001)); ctx.new_path(); ctx.arc(0, 0, 170, 0, 6.3); ctx.set_source(lingrad(0, -170, 0, 170, [(0, C("#f05a3a")), (1, C("#c0301a"))])); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.stroke()
        ctx.save(); ctx.new_path(); ctx.arc(0, 0, 170, 0, 6.3); ctx.clip(); noodles(ctx, -170, -170, 170, 170, g, nice, seed=2, n=12); ctx.restore()
        for lx, ly, rt in ((-60, -150, 0.6), (30, -140, -0.4)): ctx.save(); ctx.translate(lx, ly); ctx.rotate(rt); ctx.scale(1, 0.6); ctx.new_path(); ctx.arc(0, 0, 40, 0, 6.3); fill_grad(ctx, C("#3aa84a"), 5); ctx.restore()
        ctx.restore()
        for q in range(4): 
            u = (g * 0.5 + q / 4) % 1; ctx.new_path(); ctx.move_to(420 + q * 80, 720 - u * 140); ctx.curve_to(400 + q * 80, 680 - u * 140, 440 + q * 80, 650 - u * 140, 420 + q * 80, 610 - u * 140); ctx.set_line_width(12); ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - u)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        kit.sparkles(ctx, g)
    ctx.restore()
    for (txt, x, y, col, tt, size, rot) in LABELS.get(sid, []): label2(ctx, txt, x, y, col, lt - tt, size, rot)
    if sid == "hook": bigtext(ctx, [("Bland pasta?", 400, 110, (1, 1, 1, 1)), ("Blame the water", 520, 74, C("#ffd23f"))], lt, 2.0)
    if sid != "result": hudbar(ctx, "TASTE", taste_at(i, lt))
    kit.overlay(ctx, shots, i, lt, fno, TOTAL, BADGES, cap_y=1500)
if __name__ == "__main__": kit.main(D, shots, frame); print("total", round(TOTAL, 2))
