import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "shared")); sys.path.insert(0, HERE)
os.environ.setdefault("VIDEO_DIR", HERE)
import kit
from kit import *
from script import LABELS, BADGES
D = HERE; shots, TOTAL = load(D)
RED, GREEN, GOLD = C("#ff4f5e"), C("#2fcf6a"), C("#ffd23f")
SW, SH = 520, 900   # phone screen size
PX, PY = 540, 890

def bg(ctx, good):
    top, bot = (C("#3a1f5e"), C("#1a0f33")) if not good else (C("#124a5e"), C("#0a2433"))
    ctx.set_source(lingrad(0, 0, 0, H, [(0, top), (1, bot)])); ctx.paint()
    for q in range(10):
        x = (q * 211) % 1080; y = 380 + (q * 157) % 1100; ctx.new_path(); ctx.arc(x, y, 30 + q % 4 * 14, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.035); ctx.fill()

def subject(ctx, bright=1.0, backlit=False, sunx=170, warm=False):
    """cup of coffee on a table, with window; origin = screen center, size SWxSH"""
    ctx.new_path(); ctx.rectangle(-900, -900, 1800, 1800); ctx.set_source(lingrad(0, -SH / 2, 0, 80, [(0, C("#cfe8ff") if not warm else C("#ffe8c8")), (1, C("#f4ead8"))])); ctx.fill()
    # sun/window light
    ctx.new_path(); ctx.arc(sunx, -250, 110 if backlit else 70, 0, 6.3); ctx.set_source_rgba(1, 0.97, 0.7, 1); ctx.fill()
    if backlit:
        ctx.new_path(); ctx.arc(sunx, -250, 200, 0, 6.3); ctx.set_source_rgba(1, 1, 0.8, 0.55); ctx.fill()
    ctx.new_path(); ctx.rectangle(-900, 80, 1800, 900); ctx.set_source(lingrad(0, 80, 0, SH / 2, [(0, C("#b58a5a")), (1, C("#7a5230"))])); ctx.fill()
    shadow(ctx, 10, 210, 150, 26, 0.35)
    ctx.new_path(); ctx.arc(130, 110, 62, -1.3, 1.3); ctx.set_line_width(22); ctx.set_source_rgba(*C("#e8e0d0")); ctx.stroke()
    ctx.new_path(); ctx.move_to(-130, -10); ctx.line_to(-110, 200); ctx.curve_to(-100, 245, 100, 245, 110, 200); ctx.line_to(130, -10); ctx.close_path(); fill_grad(ctx, lingrad(-130, 0, 130, 0, [(0, C("#fffdf6")), (0.6, C("#ece4d0")), (1, C("#cfc4aa"))]), 6)
    ctx.new_path(); ctx.arc(0, -10, 130, 0, 6.3); ctx.save(); ctx.scale(1, 0.22); ctx.restore()
    ctx.save(); ctx.translate(0, -10); ctx.scale(1, 0.24); ctx.new_path(); ctx.arc(0, 0, 130, 0, 6.3); fill_grad(ctx, C("#7a4a2a"), 6 / 0.24 * 0.24); ctx.restore()
    for k in range(3):
        ctx.new_path(); ctx.move_to(-40 + k * 40, -50); ctx.curve_to(-60 + k * 40, -110, -20 + k * 40, -140, -40 + k * 40, -200); ctx.set_line_width(10); ctx.set_source_rgba(1, 1, 1, 0.65); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    if bright < 1.0:
        ctx.new_path(); ctx.rectangle(-SW / 2, -SH / 2, SW, SH); ctx.set_source_rgba(0.02, 0.02, 0.1, 1 - bright); ctx.fill()

def screen(ctx, p):
    """draw the scene with effects clipped to the screen area"""
    ctx.save(); ctx.new_path(); rrect(ctx, -SW / 2, -SH / 2, SW, SH, 34); ctx.clip()
    z = p.get("zoom", 1.0); bl = p.get("blur", 0); n = 1 if bl <= 0 else 7
    for q in range(n):
        ctx.save()
        if n > 1:
            a = q / n * 6.283; ctx.translate(bl * math.cos(a), bl * math.sin(a))
        ctx.translate(p.get("sx", 0), p.get("sy", 0)); ctx.translate(0, 120 * (z - 1)); ctx.scale(z, z)
        if n > 1: ctx.push_group()
        subject(ctx, p.get("bright", 1.0), p.get("backlit", False), p.get("sunx", 170), p.get("warm", False))
        if n > 1: ctx.pop_group_to_source(); ctx.paint_with_alpha(1.0 if q == 0 else 0.35)
        ctx.restore()
    if p.get("haze", 0): ctx.new_path(); ctx.rectangle(-SW / 2, -SH / 2, SW, SH); ctx.set_source_rgba(0.8, 0.8, 0.82, p["haze"]); ctx.fill()
    ctx.restore()

def phone(ctx, p, extra=None, scale=1.15, rot=0.0, cx=PX, cy=PY):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(scale, scale)
    shadow(ctx, 0, SH / 2 + 80, 330, 34, 0.4)
    ctx.new_path(); rrect(ctx, -SW / 2 - 26, -SH / 2 - 26, SW + 52, SH + 52, 60); fill_grad(ctx, lingrad(-300, 0, 300, 0, [(0, C("#3a3f55")), (0.5, C("#1b1e2c")), (1, C("#3a3f55"))]), 6)
    screen(ctx, p)
    if extra: extra(ctx)
    ctx.restore()

def tap_focus(ctx, x, y, age, col=GOLD):
    if age < 0: return
    k = 1 + 0.9 * max(0, 1 - age / 0.35) ** 2; ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.new_path(); ctx.rectangle(-60, -60, 120, 120); ctx.set_line_width(6); ctx.set_source_rgba(*col); ctx.stroke()
    ctx.restore()

def sparkle(ctx, x, y, r, a):
    ctx.new_path(); ctx.move_to(x, y - r); ctx.curve_to(x, y, x, y, x + r, y); ctx.curve_to(x, y, x, y, x, y + r); ctx.curve_to(x, y, x, y, x - r, y); ctx.curve_to(x, y, x, y, x, y - r); ctx.set_source_rgba(1, 1, 0.75, a); ctx.fill()

def bigtext(ctx, lines, lt, hold):
    a = 1 - ease((lt - hold) / 0.4)
    if a <= 0: return
    ctx.save(); ctx.push_group()
    for j, (s, y, sz, col) in enumerate(lines):
        k = 0.4 + 0.6 * spring((lt + 0.4 - 0.12 * j) / 0.45)
        ctx.save(); ctx.translate(W / 2, y); ctx.scale(k, k); text(ctx, s, 5, 9, sz, (0, 0, 0, .3), stroke=(0, 0, 0, .3), sw=18, ink=False); text(ctx, s, 0, 0, sz, col, stroke=INK, sw=15, ink=False); ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()

BAD = dict(blur=7, haze=0.18, bright=0.55, backlit=True)
def frame(ctx, i, lt, fno=0):
    s = shots[i]; sid = s["id"]; g = s["start"] + lt; good = sid in ("face", "grid", "angle", "edit", "result")
    bg(ctx, good)
    z = 1.0 + 0.05 * max(0, 1 - lt / 0.2) ** 2; ctx.save(); ctx.translate(W / 2, 900); ctx.scale(z, z); ctx.translate(-W / 2, -900)
    if sid in ("hook", "end"):
        phone(ctx, BAD, rot=-0.02 + 0.01 * math.sin(g * 2))
    elif sid == "lens":
        # phone back with camera, smudges, wiping cloth
        ctx.save(); ctx.translate(PX, PY); shadow(ctx, 0, SH / 2 + 80, 330, 34, 0.4)
        ctx.new_path(); rrect(ctx, -SW / 2 - 26, -SH / 2 - 26, SW + 52, SH + 52, 60); fill_grad(ctx, lingrad(-300, -400, 300, 400, [(0, C("#6a7bd0")), (1, C("#3a2f80"))]), 6)
        ctx.new_path(); rrect(ctx, -250, -SH / 2 + 10, 300, 300, 56); fill_grad(ctx, lingrad(0, -400, 0, -100, [(0, C("#2a2d3a")), (1, C("#12141e"))]), 6)
        for (lx, ly) in ((-170, -SH / 2 + 80), (-60, -SH / 2 + 80), (-115, -SH / 2 + 190)):
            ctx.new_path(); ctx.arc(lx, ly, 46, 0, 6.3); fill_grad(ctx, lingrad(lx, ly - 46, lx, ly + 46, [(0, C("#4a5070")), (1, C("#0a0a12"))]), 5); ctx.new_path(); ctx.arc(lx, ly, 22, 0, 6.3); ctx.set_source_rgba(*C("#1a2a5a")); ctx.fill()
            ctx.new_path(); ctx.arc(lx - 10, ly - 12, 8, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
        wipe = ease((lt - 1.2) / 1.0)
        for q in range(7):
            x = -190 + (q * 53) % 190; y = -SH / 2 + 40 + (q * 71) % 230
            if (x + 190) / 190 > wipe or q % 3 == 0 and wipe < 0.95:
                ctx.new_path(); ctx.arc(x, y, 36 + q % 3 * 8, 0, 6.3); ctx.set_source_rgba(0.9, 0.85, 0.7, 0.4 * (1 - wipe * (0.0 if (x + 190) / 190 > wipe else 1))); ctx.fill()
        if 1.2 < lt < 2.4:
            u = (lt - 1.2) / 1.0; ctx.save(); ctx.translate(-250 + 330 * u, -SH / 2 + 160 + 20 * math.sin(u * 18)); ctx.rotate(0.3); ctx.new_path(); rrect(ctx, -70, -45, 140, 90, 18); fill_grad(ctx, lingrad(0, -45, 0, 45, [(0, C("#ffe680")), (1, C("#e8b830"))]), 5); ctx.restore()
        if lt > 2.2: 
            for q in range(5): sparkle(ctx, -170 + q * 50, -SH / 2 + 60 + (q * 37) % 160, 14, 0.9 * max(0, 1 - (lt - 2.2) / 0.8))
        ctx.restore()
    elif sid == "zoom":
        u = ease((lt - 1.5) / 0.9)
        p = dict(zoom=lerp(3.0, 1.35, u), blur=lerp(9, 0, u), haze=lerp(0.25, 0, u), bright=1.0)
        phone(ctx, p)
        # pinch fingers (first half) and walking arrow (second)
        if lt < 1.5:
            for sg in (-1, 1): ctx.new_path(); ctx.arc(PX + sg * (70 + 50 * math.sin(lt * 3)), PY + sg * (40 + 30 * math.sin(lt * 3)), 36, 0, 6.3); ctx.set_source_rgba(1, 0.85, 0.7, 0.95); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(*INK); ctx.stroke()
            k = spring((lt - 0.3) / 0.4); ctx.save(); ctx.translate(PX, 460); ctx.scale(max(k, .001), max(k, .001)); ctx.new_path(); rrect(ctx, -90, -32, 180, 64, 32); ctx.set_source_rgba(*RED); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(*INK); ctx.stroke(); text(ctx, "10x", 0, 2, 40, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
        else:
            k = spring((lt - 1.5) / 0.4); ctx.save(); ctx.translate(PX, 1290); ctx.scale(max(k, .001), max(k, .001)); text(ctx, "walk closer >>", 0, 0, 62, (1, 1, 1, 1), stroke=INK, sw=12, ink=False); ctx.restore()
    elif sid == "light":
        phone(ctx, dict(bright=lerp(1.0, 0.42, ease(lt / 0.9)), backlit=True, haze=0.1, sunx=0))
        if lt > 0.9: ctx.save(); ctx.translate(PX, PY - 380); ctx.scale(1, 1); ctx.restore()
    elif sid == "face":
        phone(ctx, dict(bright=1.0, sunx=-170, warm=True), extra=lambda c: tap_focus(c, 0, 90, lt - 1.0))
        if lt > 1.4:
            for q in range(6): sparkle(ctx, PX - 220 + (q * 97) % 440, PY - 250 + (q * 131) % 500, 12 + q % 3 * 4, 0.9 * (0.5 + 0.5 * math.sin(g * 4 + q)))
    elif sid == "grid":
        def gridx(c):
            c.set_line_width(3); c.set_source_rgba(1, 1, 1, 0.7)
            for k in (1, 2): c.new_path(); c.move_to(-SW / 2 + SW * k / 3, -SH / 2); c.line_to(-SW / 2 + SW * k / 3, SH / 2); c.stroke(); c.new_path(); c.move_to(-SW / 2, -SH / 2 + SH * k / 3); c.line_to(SW / 2, -SH / 2 + SH * k / 3); c.stroke()
            k = spring((lt - 1.0) / 0.4); c.save(); c.translate(-SW / 6, SH / 6); c.scale(max(k, .001), max(k, .001)); c.new_path(); c.arc(0, 0, 22, 0, 6.3); c.set_source_rgba(*GOLD); c.fill(); c.restore()
        u = ease((lt - 0.8) / 0.8); phone(ctx, dict(zoom=1.0, sx=lerp(0, 90, u), sy=lerp(0, -80, u), warm=True, sunx=-170), extra=gridx)
    elif sid == "angle":
        u = ease((lt - 0.5) / 1.0)
        phone(ctx, dict(zoom=lerp(1.0, 1.6, u), sy=lerp(0, -170, u), warm=True, sunx=-170))
        ctx.save(); ctx.translate(PX + 380, 1380); ctx.new_path(); ctx.arc(0, 0, 60, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.12); ctx.fill()
        ctx.rotate(lerp(0.2, -0.45, u)); ctx.new_path(); rrect(ctx, -60, -12, 120, 24, 12); ctx.set_source_rgba(*GOLD); ctx.fill(); ctx.restore()
    elif sid == "edit":
        u = ease((lt - 0.6) / 1.2)
        phone(ctx, dict(bright=lerp(0.7, 1.0, u), warm=True, sunx=-170, haze=lerp(0.1, 0, u)))
        ctx.save(); ctx.translate(PX, 1440); ctx.new_path(); rrect(ctx, -300, -4, 600, 12, 6); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill(); ctx.new_path(); rrect(ctx, -300, -4, 600 * (0.15 + 0.5 * u), 12, 6); ctx.set_source_rgba(*GOLD); ctx.fill()
        ctx.new_path(); ctx.arc(-300 + 600 * (0.15 + 0.5 * u), 2, 22, 0, 6.3); fill_grad(ctx, (1, 1, 1, 1), 5); text(ctx, "shadows", -240, -50, 34, (1, 1, 1, 0.9), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
    elif sid == "result":
        for j, (dx, dy, rot, p) in enumerate(((-250, 0, -0.08, dict(warm=True, sunx=-170)), (250, -40, 0.07, dict(warm=True, sunx=-170, zoom=1.4, sy=-100)), (0, 330, 0.02, dict(warm=True, sunx=-170, zoom=1.2)))):
            k = spring((lt - 0.2 - 0.25 * j) / 0.5)
            phone(ctx, p, scale=max(0.55 * k, .001), rot=rot, cx=PX + dx, cy=PY - 160 + dy)
        for q in range(8):
            u = ((lt * 0.5 + q / 8) % 1); ctx.save(); ctx.translate(180 + (q * 131) % 760, 1300 - u * 700); ctx.new_path(); ctx.move_to(0, 12); ctx.curve_to(-30, -12, -12, -30, 0, -12); ctx.curve_to(12, -30, 30, -12, 0, 12); ctx.set_source_rgba(1, 0.3, 0.45, 1 - u); ctx.fill(); ctx.restore()
    ctx.restore()
    for (txt, x, y, col, tt, size, rot) in LABELS.get(sid, []): label2(ctx, txt, x, y, col, lt - tt, size, rot)
    if sid == "hook": bigtext(ctx, [("Bad photos?", 360, 110, (1, 1, 1, 1)), ("Not the camera", 480, 76, C("#ffd23f"))], lt, 2.3)
    kit.overlay(ctx, shots, i, lt, fno, TOTAL, BADGES, cap_y=1560)
if __name__ == "__main__": kit.main(D, shots, frame); print("total", round(TOTAL, 2))
