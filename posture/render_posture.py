import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "shared")); sys.path.insert(0, HERE)
os.environ.setdefault("VIDEO_DIR", HERE)
import kit
from kit import *
from script import LABELS, BADGES
D = HERE; shots, TOTAL = load(D)
RED, GREEN, GOLD = C("#ff4f5e"), C("#2fcf6a"), C("#ffd23f")
FLOOR = 1300
BAD = dict(sx=450, sy=880, hx=535, hy=820, kx=570, ky=1050, fx=575, fy=1290, cross=0, hand=(690, 975), mon=1000, pain=0.6, stand=0, mood=0)
POSE = dict(
 hook=BAD, low=dict(BAD, pain=0.85), legs=dict(BAD, fx=610, fy=1190, cross=1, pain=0.92), sit=dict(BAD, fx=610, fy=1190, cross=1, pain=1.0),
 eye=dict(BAD, sx=385, sy=835, hx=392, hy=735, hand=(690, 960), mon=790, pain=0.5, mood=1, fx=610, fy=1190, cross=1),
 feet=dict(BAD, sx=385, sy=835, hx=392, hy=735, hand=(690, 960), mon=790, pain=0.25, mood=1),
 move=dict(BAD, sx=420, sy=800, hx=424, hy=700, kx=424, ky=1130, fx=430, fy=1290, hand=(500, 560), mon=790, pain=0.1, stand=1, mood=2),
 result=dict(BAD, sx=385, sy=835, hx=392, hy=735, hand=(690, 960), mon=790, pain=0.0, mood=2), end=BAD)
def pose_at(i, lt):
    sid = shots[i]["id"]; cur = POSE[sid]; prv = POSE[shots[i - 1]["id"]] if i > 0 else cur; u = ease(lt / 0.7)
    o = {}
    for k, v in cur.items():
        a = prv[k]
        o[k] = (tuple(lerp(a[j], v[j], u) for j in range(2)) if isinstance(v, tuple) else (v if k in ("cross", "mood") else lerp(a, v, u)))
    o["cross"] = cur["cross"]; o["mood"] = cur["mood"]
    return o

def bg(ctx, good):
    top, bot = (C("#ffe8d0"), C("#ffd0b0")) if not good else (C("#d8f5e0"), C("#b8e8c8"))
    ctx.set_source(lingrad(0, 0, 0, FLOOR, [(0, top), (1, bot)])); ctx.paint()
    ctx.new_path(); ctx.rectangle(0, FLOOR, W, H - FLOOR); ctx.set_source(lingrad(0, FLOOR, 0, H, [(0, C("#9a7a5a")), (1, C("#6a4e34"))])); ctx.fill()
    ctx.new_path(); rrect(ctx, 760, 560, 240, 240, 14); fill_grad(ctx, lingrad(0, 560, 0, 800, [(0, C("#9ad0f0")), (1, C("#e8f4ff"))]), 5)
    ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(6); ctx.new_path(); ctx.move_to(880, 560); ctx.line_to(880, 800); ctx.move_to(760, 680); ctx.line_to(1000, 680); ctx.stroke()

def limb(ctx, pts, w, col, ink=True):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for ww, c in ((w + 10, INK), (w, col)):
        ctx.new_path(); ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.set_line_width(ww); ctx.set_source_rgba(*c); ctx.stroke()

def desk_and_monitor(ctx, mon, lt, g):
    ctx.new_path(); rrect(ctx, 590, 1010, 440, 26, 8); fill_grad(ctx, lingrad(0, 1010, 0, 1036, [(0, C("#c9985a")), (1, C("#9a6e3a"))]), 5)
    for lx in (620, 990): ctx.new_path(); ctx.rectangle(lx - 10, 1036, 20, FLOOR - 1036); ctx.set_source_rgba(*C("#8a6234")); ctx.fill_preserve(); ctx.set_line_width(4); ctx.set_source_rgba(*INK); ctx.stroke()
    # monitor stand: books if high
    base = 1010
    if mon < 900:
        for j, c in enumerate(("#4a6cf0", "#e86a4a", "#2fb6a0", "#e8b830")):
            ctx.new_path(); rrect(ctx, 760 + 6 * (j % 2), base - 34 - 34 * j, 200, 34, 4); fill_grad(ctx, C(c), 4)
        base -= 136
    ctx.new_path(); rrect(ctx, 840, base - 40, 40, 40, 4); fill_grad(ctx, C("#6a6f80"), 4)
    top = mon - 100 if mon < 900 else 900
    top = base - 40 - 230; 
    ctx.new_path(); rrect(ctx, 740, top, 240, 190, 14); fill_grad(ctx, lingrad(0, top, 0, top + 190, [(0, C("#3a3f55")), (1, C("#1a1c28"))]), 5)
    ctx.new_path(); rrect(ctx, 752, top + 12, 216, 166, 6); ctx.set_source(lingrad(0, top, 0, top + 190, [(0, C("#7ab0f8")), (1, C("#a8d0ff"))])); ctx.fill()
    for k in range(4): ctx.new_path(); rrect(ctx, 770, top + 34 + k * 30, 120 - k * 14, 10, 4); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
    ctx.new_path(); rrect(ctx, 640, 996, 160, 14, 6); fill_grad(ctx, C("#4a4f60"), 3)
    return top

def person(ctx, p, g, top):
    stand = p["stand"]; hx, hy = p["hx"], p["hy"]; sx, sy = p["sx"], p["sy"]
    hip = (lerp(380, 424, stand), lerp(1030, 990, stand)); knee = (p["kx"], p["ky"]); foot = (p["fx"], p["fy"])
    SHIRT, PANTS, SKIN = C("#2fb6a0"), C("#3a4a8a"), C("#f0c090")
    # chair
    if stand < 0.5:
        ctx.new_path(); rrect(ctx, 300, 1025, 190, 28, 12); fill_grad(ctx, C("#c0392b"), 5)
        ctx.new_path(); rrect(ctx, 290, 860, 40, 180, 14); fill_grad(ctx, C("#c0392b"), 5)
        limb(ctx, [(395, 1050), (395, 1250)], 14, C("#4a4f60")); limb(ctx, [(330, 1270), (460, 1270)], 14, C("#4a4f60"))
    shadow(ctx, 480, FLOOR + 10, 280, 24, 0.25)
    # back leg (cross) drawn first
    if p["cross"]: limb(ctx, [hip, (knee[0] - 10, knee[1] - 10), (knee[0] + 120, knee[1] + 40)], 54, PANTS)
    limb(ctx, [hip, knee, foot], 56, PANTS)
    sh_ = (foot[0] + 38, foot[1]); limb(ctx, [foot, sh_], 30, C("#f4f4f4"))
    # torso
    mid = ((hip[0] + sx) / 2 - (sx - hip[0]) * 0.12 - 18 * (1 - stand), (hip[1] + sy) / 2)
    limb(ctx, [hip, mid, (sx, sy)], 100, SHIRT)
    # arm
    hnd = p["hand"]; elb = ((sx + hnd[0]) / 2, (sy + hnd[1]) / 2 + (70 if not stand else 10) + (0 if not stand else -40))
    limb(ctx, [(sx, sy), elb, hnd], 34, SHIRT); ctx.new_path(); ctx.arc(hnd[0], hnd[1], 20, 0, 6.3); fill_grad(ctx, SKIN, 4)
    # neck + head
    limb(ctx, [(sx, sy), (hx - 8, hy + 50)], 34, SKIN)
    ctx.save(); ctx.translate(hx, hy); tilt = clamp((hx - sx) / 140) * 0.4; ctx.rotate(tilt)
    ctx.new_path(); ctx.arc(0, 0, 66, 0, 6.3); fill_grad(ctx, lingrad(0, -66, 0, 66, [(0, C("#ffd5a8")), (1, C("#e8b080"))]), 6)
    ctx.new_path(); ctx.arc(-8, -14, 68, math.pi * 0.95, math.pi * 2.15); ctx.close_path(); fill_grad(ctx, C("#4a3020"), 5)
    ctx.new_path(); ctx.arc(30, -6, 8, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill()
    m = p["mood"]; ctx.new_path()
    if m == 0: ctx.arc(30, 40, 16, math.pi * 1.2, math.pi * 1.8)
    elif m == 1: ctx.move_to(14, 34); ctx.line_to(46, 34)
    else: ctx.arc(30, 22, 20, 0.2, math.pi - 0.2)
    ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()
    # pain glow on lower back
    pn = p["pain"]
    if pn > 0.02:
        r = 90 + 20 * math.sin(g * 6) * pn; gx, gy = hip[0] - 40 + (sx - hip[0]) * 0.25, hip[1] - 80
        gr = cairo.RadialGradient(gx, gy, 0, gx, gy, r); gr.add_color_stop_rgba(0, 1, 0.1, 0.1, 0.85 * pn); gr.add_color_stop_rgba(1, 1, 0.1, 0.1, 0)
        ctx.new_path(); ctx.arc(gx, gy, r, 0, 6.3); ctx.set_source(gr); ctx.fill()

def pain_hud(ctx, pn):
    ctx.save(); ctx.translate(W / 2, 1700)
    ctx.new_path(); rrect(ctx, -300, -40, 600, 80, 40); ctx.set_source_rgba(0.1, 0.1, 0.18, 0.8); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.stroke()
    text(ctx, "BACK PAIN", -190, 2, 26, (1, 1, 1, 0.85), stroke=(0, 0, 0, 0), sw=0, ink=False)
    ctx.new_path(); rrect(ctx, -90, -14, 360, 28, 14); ctx.set_source_rgba(1, 1, 1, 0.2); ctx.fill()
    col = GREEN if pn < 0.35 else (C("#ffb02e") if pn < 0.7 else RED)
    ctx.new_path(); rrect(ctx, -90, -14, max(28, 360 * pn), 28, 14); ctx.set_source_rgba(*col); ctx.fill(); ctx.restore()

def bigtext(ctx, lines, lt, hold):
    a = 1 - ease((lt - hold) / 0.4)
    if a <= 0: return
    ctx.save(); ctx.push_group()
    for j, (s, y, sz, col) in enumerate(lines):
        k = 0.4 + 0.6 * spring((lt + 0.4 - 0.12 * j) / 0.45)
        ctx.save(); ctx.translate(W / 2, y); ctx.scale(k, k); text(ctx, s, 5, 9, sz, (0, 0, 0, .3), stroke=(0, 0, 0, .3), sw=18, ink=False); text(ctx, s, 0, 0, sz, col, stroke=INK, sw=15, ink=False); ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()

def clock(ctx, x, y, t, fast, col):
    ctx.save(); ctx.translate(x, y); ctx.new_path(); ctx.arc(0, 0, 80, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*INK); ctx.stroke()
    for h, ln, sp in ((0, 48, 1.0), (1, 62, 12.0)):
        a = t * fast * sp - math.pi / 2; ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(ln * math.cos(a), ln * math.sin(a)); ctx.set_line_width(8); ctx.set_source_rgba(*col); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()

def frame(ctx, i, lt, fno=0):
    s = shots[i]; sid = s["id"]; g = s["start"] + lt; good = sid in ("eye", "feet", "move", "result")
    bg(ctx, good); p = pose_at(i, lt)
    z = 1.0 + 0.05 * max(0, 1 - lt / 0.2) ** 2; ctx.save(); ctx.translate(W / 2, 960); ctx.scale(z, z); ctx.translate(-W / 2, -960 + 40)
    top = desk_and_monitor(ctx, p["mon"], lt, g)
    person(ctx, p, g, top)
    if sid in ("eye", "feet", "result"):
        ctx.new_path(); ctx.move_to(p["hx"] + 40, p["hy"] - 6); ctx.line_to(745, top + 40); ctx.set_line_width(6); ctx.set_dash([16, 12]); ctx.set_source_rgba(*GREEN); ctx.stroke(); ctx.set_dash([])
    if sid in ("hook", "low", "end"):
        ctx.new_path(); ctx.move_to(p["hx"] + 40, p["hy"] + 10); ctx.line_to(745, top + 150); ctx.set_line_width(6); ctx.set_dash([16, 12]); ctx.set_source_rgba(*RED); ctx.stroke(); ctx.set_dash([])
    if sid == "feet" and lt > 0.9:
        k = spring((lt - 0.9) / 0.4); ctx.save(); ctx.translate(p["kx"], p["ky"]); ctx.scale(max(k, .001), max(k, .001)); ctx.new_path(); ctx.arc(0, 0, 70, math.pi / 2, math.pi); ctx.set_line_width(8); ctx.set_source_rgba(*GREEN); ctx.stroke(); text(ctx, "90", -90, 80, 40, GREEN, stroke=INK, sw=8, ink=False); ctx.restore()
    if sid == "legs": 
        k = spring((lt - 1.0) / 0.4); ctx.save(); ctx.translate(640, 1250); ctx.scale(max(k, .001), max(k, .001)); text(ctx, "no floor!", 0, 0, 44, RED, stroke=INK, sw=9, ink=False); ctx.restore()
    if sid == "sit": clock(ctx, 870, 420, lt, 6.0, C("#e8382f"))
    if sid == "move":
        clock(ctx, 870, 420, lt, 3.0, C("#1fa85a"))
        for q in range(5): u = (lt * 0.8 + q / 5) % 1; ctx.new_path(); ctx.arc(480 + (q - 2) * 40, 520 - u * 120, 8, 0, 6.3); ctx.set_source_rgba(1, 0.9, 0.3, 1 - u); ctx.fill()
    if sid == "result":
        for q in range(12): x = 140 + (q * 137) % 860; y = 520 + (q * 91) % 700; r = 8 + q % 3 * 4; a = 0.5 + 0.4 * math.sin(g * 3 + q); ctx.new_path(); ctx.arc(x, y, r, 0, 6.3); ctx.set_source_rgba(1, 1, 0.5, a); ctx.fill()
    ctx.restore()
    for (txt, x, y, col, tt, size, rot) in LABELS.get(sid, []): label2(ctx, txt, x, y, col, lt - tt, size, rot)
    if sid == "hook": bigtext(ctx, [("Back pain?", 380, 110, (1, 1, 1, 1)), ("Not your chair", 500, 76, C("#ffd23f"))], lt, 2.1)
    pain_hud(ctx, p["pain"])
    kit.overlay(ctx, shots, i, lt, fno, TOTAL, BADGES, cap_y=1530)
if __name__ == "__main__": kit.main(D, shots, frame); print("total", round(TOTAL, 2))
