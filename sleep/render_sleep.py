import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "shared")); sys.path.insert(0, HERE)
os.environ.setdefault("VIDEO_DIR", HERE)
from hq import *
from script import LABELS
D = HERE; C = hexc
PAD, ENDPAD = 0.45, 1.0
vo = json.load(open(os.path.join(D, "vo.json")))
shots = []; t0 = 0.0
for i, v in enumerate(vo):
    d = v["dur"] + PAD + (ENDPAD if i == len(vo) - 1 else 0)
    shots.append(dict(id=v["id"], text=v["text"], vod=v["dur"], words=v.get("words"), start=t0, dur=d)); t0 += d
TOTAL = t0; ORDER = [s["id"] for s in shots]
json.dump([dict(id=s["id"], start=s["start"], dur=s["dur"]) for s in shots], open(os.path.join(D, "shots.json"), "w"))
HX, HY = 250, 1018      # head position on pillow

def room(ctx, t, lamp=0.0, tint=None, open_win=0.0):
    X0, Y0, X1, Y1 = -500, -400, 1580, 2400
    ctx.set_source(lingrad(0, 0, 0, 1300, [(0, C("#121a45")), (1, C("#232f72"))])); ctx.rectangle(X0, Y0, X1 - X0, 1300 - Y0); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.025)
    for x in range(X0, X1, 70): ctx.rectangle(x, Y0, 28, 1700)
    ctx.fill()
    # window
    wx, wy, ww, wh = 90, 190, 290, 400
    ctx.new_path(); ctx.rectangle(wx - 16, wy - 16, ww + 32, wh + 32); fs(ctx, C("#d8d2ee"), 6)
    ctx.new_path(); ctx.rectangle(wx, wy, ww, wh); ctx.set_source(lingrad(0, wy, 0, wy + wh, [(0, C("#070b24")), (1, C("#1a2a6a"))])); ctx.fill()
    rg = random.Random(5)
    for i in range(22):
        sx, sy = rg.uniform(wx + 10, wx + ww - 10), rg.uniform(wy + 10, wy + wh - 80); a = 0.4 + 0.5 * math.sin(t * 1.5 + i)
        ctx.new_path(); ctx.arc(sx, sy, rg.uniform(1.5, 3.2), 0, 6.3); ctx.set_source_rgba(1, 1, 0.9, max(0.1, a)); ctx.fill()
    ctx.new_path(); ctx.arc(wx + 200, wy + 110, 46, 0, 6.3); ctx.set_source_rgba(*C("#fff3c4")); ctx.fill()
    ctx.new_path(); ctx.arc(wx + 222, wy + 98, 42, 0, 6.3); ctx.set_source_rgba(*C("#0a1030")); ctx.fill()
    ctx.new_path(); ctx.move_to(wx + ww / 2, wy); ctx.line_to(wx + ww / 2, wy + wh); ctx.move_to(wx, wy + wh / 2); ctx.line_to(wx + ww, wy + wh / 2)
    ctx.set_line_width(10); ctx.set_source_rgba(*C("#d8d2ee")); ctx.stroke_preserve(); ctx.set_line_width(2); ctx.set_source_rgba(*INK); ctx.stroke()
    ctx.new_path(); ctx.move_to(wx - 40, wy - 40); ctx.line_to(wx + 70, wy - 40); ctx.curve_to(wx + 40, wy + 150, wx + 90, wy + 300, wx + 50, wy + wh + 40); ctx.line_to(wx - 40, wy + wh + 40); ctx.close_path()
    ctx.set_source(lingrad(wx - 40, 0, wx + 70, 0, [(0, C("#6a5acd")), (1, C("#4a3fa0"))])); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(*INK); ctx.stroke()
    # floor + rug
    ctx.new_path(); ctx.rectangle(X0, 1250, X1 - X0, Y1 - 1250); ctx.set_source(lingrad(0, 1250, 0, 1700, [(0, C("#2c2150")), (1, C("#1c1538"))])); ctx.fill()
    ctx.new_path(); ell(ctx, 520, 1330, 520, 60); ctx.set_source_rgba(*C("#4a3a8a", 0.7)); ctx.fill()
    # bed
    shadow(ctx, 520, 1262, 470, 22, 0.45)
    ctx.new_path(); ctx.rectangle(80, 920, 50, 330); fill_grad(ctx, lingrad(80, 0, 130, 0, [(0, C("#9a6b45")), (1, C("#6f4a2e"))]), 6)
    ctx.new_path(); ctx.rectangle(110, 1160, 840, 90); fill_grad(ctx, lingrad(0, 1160, 0, 1250, [(0, C("#8a6a9a")), (1, C("#5e4478"))]), 6)
    ctx.new_path(); rrect(ctx, 120, 1060, 820, 110, 30); fill_grad(ctx, lingrad(0, 1060, 0, 1170, [(0, C("#f1eefc")), (1, C("#cfc8ea"))]), 6)
    ctx.new_path(); rrect(ctx, 150, 995, 190, 80, 36); fill_grad(ctx, lingrad(0, 995, 0, 1075, [(0, (1, 1, 1, 1)), (1, C("#d9d4ee"))]), 6)
    # bedside table
    ctx.new_path(); ctx.rectangle(960, 1090, 100, 170); fill_grad(ctx, lingrad(960, 0, 1060, 0, [(0, C("#8a6a4a")), (1, C("#5c4430"))]), 6)
    ctx.new_path(); ctx.rectangle(950, 1078, 120, 20); fs(ctx, C("#a98159"), 5)
    # lamp
    if lamp > 0.01:
        g = cairo.RadialGradient(1010, 990, 20, 1010, 990, 520); g.add_color_stop_rgba(0, 1, 0.82, 0.45, 0.45 * lamp); g.add_color_stop_rgba(1, 1, 0.82, 0.45, 0)
        ctx.set_source(g); ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0); ctx.fill()
    ctx.new_path(); ctx.rectangle(1004, 1000, 12, 80); fs(ctx, C("#5b4a3a"), 4)
    ctx.new_path(); ctx.move_to(960, 1000); ctx.line_to(1060, 1000); ctx.line_to(1042, 930); ctx.line_to(978, 930); ctx.close_path(); fill_grad(ctx, lingrad(960, 0, 1060, 0, [(0, mix(C("#4a4568"), C("#fbe3a6"), lamp)), (1, mix(C("#3a3558"), C("#f4c868"), lamp))]), 5)
    # tint overlay applied by caller

def digital(ctx, x, y, s, txt, col="#ff4f5e"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); rrect(ctx, -70, -34, 140, 68, 10); fill_grad(ctx, lingrad(0, -34, 0, 34, [(0, C("#1b1d28")), (1, C("#0a0b12"))]), 5)
    text(ctx, txt, 0, 0, 42, C(col), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()

def sleeper(ctx, mode, t, shade=0.0):
    """head on pillow + blanket.  mode: awake / closed / smile"""
    x, y = HX, HY
    # blanket
    ctx.new_path(); ctx.move_to(330, 1085); ctx.curve_to(420, 1010, 560, 1030, 700, 1040); ctx.curve_to(820, 1040, 900, 1060, 930, 1080); ctx.line_to(930, 1170); ctx.line_to(330, 1170); ctx.close_path()
    fill_grad(ctx, lingrad(0, 1010, 0, 1170, [(0, C("#6a8cf0")), (1, C("#3f5fc0"))]), 6)
    ctx.set_source_rgba(1, 1, 1, 0.16); ctx.set_line_width(10)
    for k in range(5): ctx.new_path(); ctx.move_to(420 + k * 110, 1050 + (k % 2) * 4); ctx.line_to(400 + k * 110, 1168); ctx.stroke()
    breathe = 3 * math.sin(t * 1.6) if mode != "awake" else 1.5 * math.sin(t * 2.5)
    ctx.new_path(); ctx.arc(x, y + breathe * 0.0, 54, 0, 6.3); fill_grad(ctx, lingrad(x, y - 54, x, y + 54, [(0, C("#ffd9b8")), (1, C("#f0b88e"))]), 5)
    ctx.new_path(); ctx.arc(x, y - 6, 56, math.pi * 1.0, math.pi * 2.05); ctx.close_path(); fill_grad(ctx, lingrad(x, y - 60, x, y, [(0, C("#4a3326")), (1, C("#2e1f16"))]), 5)
    for dx in (-18, 22):
        if mode == "awake":
            ctx.new_path(); ctx.arc(x + dx, y + 4, 12, 0, 6.3); fs(ctx, (1, 1, 1, 1), 3)
            ctx.new_path(); ctx.arc(x + dx + 2 * math.sin(t * 2), y + 5, 5.5, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill()
            ctx.new_path(); ctx.arc(x + dx, y + 20, 11, 0.3, math.pi - 0.3); ctx.set_line_width(3); ctx.set_source_rgba(0.5, 0.3, 0.55, 0.55); ctx.stroke()
        else:
            ctx.new_path(); ctx.arc(x + dx, y + 2, 11, 0.15, math.pi - 0.15); ctx.set_line_width(4); ctx.set_source_rgba(*INK); ctx.stroke()
    if mode == "smile": ctx.new_path(); ctx.arc(x + 2, y + 24, 14, 0.25, math.pi - 0.25); ctx.set_line_width(4); ctx.set_source_rgba(*INK); ctx.stroke()
    else: ctx.new_path(); ctx.move_to(x - 10, y + 32); ctx.line_to(x + 14, y + 32); ctx.set_line_width(4); ctx.set_source_rgba(*INK); ctx.stroke()

def zzz(ctx, x, y, t, n=3):
    for i in range(n):
        u = ((t * 0.5) + i / n) % 1
        ctx.save(); ctx.translate(x + 50 * u + i * 8, y - 150 * u); text(ctx, "z", 0, 0, 40 + 36 * u, C("#c9bfff", 1 - u), stroke=(1, 1, 1, 0), sw=0, ink=False); ctx.restore()

def thermo(ctx, x, y, level, col, k=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.new_path(); rrect(ctx, -22, -150, 44, 220, 22); fs(ctx, (1, 1, 1, 1), 6); ctx.new_path(); ctx.arc(0, 90, 40, 0, 6.3); fs(ctx, C(col), 6)
    lv = 170 * level; ctx.new_path(); ctx.rectangle(-9, 70 - lv, 18, lv + 14); ctx.set_source_rgba(*C(col)); ctx.fill(); ctx.restore()

def phone_prop(ctx, x, y, rot, glow=1.0, w=76, h=140):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.new_path(); rrect(ctx, -w / 2, -h / 2, w, h, 12)
    if glow > 0.2: fill_grad(ctx, lingrad(0, -h / 2, 0, h / 2, [(0, C("#6a9cf0")), (1, C("#2a4fa8"))]), 4)
    else: fs(ctx, C("#1a1c28"), 4)
    ctx.restore()

def cup(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(70, -50, 34, -1.3, 1.3); ctx.set_line_width(16); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(8); ctx.set_source_rgba(*C("#f4efe6")); ctx.stroke()
    ctx.new_path(); ctx.move_to(-62, -110); ctx.line_to(62, -110); ctx.line_to(48, 0); ctx.curve_to(40, 14, -40, 14, -48, 0); ctx.close_path(); fill_grad(ctx, lingrad(-62, 0, 62, 0, [(0, C("#ffffff")), (1, C("#d9d2c4"))]), 6)
    ctx.new_path(); ell(ctx, 0, -110, 62, 12); fs(ctx, C("#6b3f22"), 5)
    for q in range(3):
        u = ((t * 0.6) + q / 3) % 1; ctx.new_path(); ctx.move_to(-24 + q * 24, -124 - 90 * u); ctx.curve_to(-40 + q * 24, -150 - 90 * u, -8 + q * 24, -170 - 90 * u, -24 + q * 24, -200 - 90 * u)
        ctx.set_line_width(9); ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - u)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()

def sparkle(ctx, x, y, r, a):
    ctx.new_path(); ctx.move_to(x, y - r); ctx.curve_to(x, y, x, y, x + r, y); ctx.curve_to(x, y, x, y, x, y + r); ctx.curve_to(x, y, x, y, x - r, y); ctx.curve_to(x, y, x, y, x, y - r)
    ctx.set_source_rgba(1, 1, 0.8, a); ctx.fill()

CAM = dict(hook=(540, 840, 1.1), phone=(540, 840, 1.1), coffee=(540, 840, 1.1), clock=(540, 840, 1.1), hot=(540, 840, 1.1), bedtime=(540, 840, 1.1),
           dim=(560, 850, 1.1), cool=(540, 840, 1.1), breathe=(540, 840, 1.1), week=(540, 840, 1.1), end=(540, 840, 1.1))
def camera(i, lt, g):
    s = shots[i]; tgt = CAM[s["id"]]; prev = CAM[shots[i - 1]["id"]] if i > 0 else tgt
    u = ease(lt / 0.6); cx, cy, z = (lerp(prev[j], tgt[j], u) for j in range(3))
    if s["id"] not in ("hook", "end"): z *= 1 + 0.04 * clamp(lt / s["dur"])
    z *= 1 + 0.05 * max(0, 1 - lt / 0.22) ** 2
    return cx + 3 * math.sin(g * 0.9), cy + 3 * math.cos(g * 0.7), z

def hook(ctx, lt):
    a = 1 - ease((lt - 2.4) / 0.4)
    if a <= 0: return
    ctx.save(); ctx.push_group()
    for j, (s, y, sz, col) in enumerate((("Still awake", 210, 104, (1, 1, 1, 1)), ("at 2 AM?", 340, 120, C("#ffd23f")))):
        k = 0.4 + 0.6 * spring((lt + 0.4 - 0.12 * j) / 0.45)
        ctx.save(); ctx.translate(W / 2, y); ctx.scale(k, k); text(ctx, s, 5, 9, sz, (0, 0, 0, .35), stroke=(0, 0, 0, .35), sw=18, ink=False); text(ctx, s, 0, 0, sz, col, stroke=INK, sw=15, ink=False); ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()

def frame(ctx, i, lt, fno=0):
    s = shots[i]; sid = s["id"]; g = s["start"] + lt; dur = s["dur"]; idx = ORDER.index(sid)
    def past(n): return idx > ORDER.index(n)
    ctx.set_source_rgb(0, 0, 0); ctx.paint()
    cx, cy, z = camera(i, lt, g)
    ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    lamp = dict(hook=0, phone=1, coffee=0.6, clock=0.0, hot=1, bedtime=0.7).get(sid, 0.0)
    if sid == "dim": lamp = 1 - ease((lt - 0.6) / 1.2)
    if sid in ("cool", "breathe", "week"): lamp = 0.0
    if sid == "end": lamp = 0.0
    tint = None; hotk = 0.0
    room(ctx, g, lamp)
    mode = "awake"
    if sid in ("breathe",): mode = "closed" if lt > 0.8 else "awake"
    if sid == "week": mode = "smile"
    if sid == "cool": mode = "awake" if lt < 1.8 else "closed"
    if sid == "dim": mode = "awake" if lt < 2.2 else "closed"
    sleeper(ctx, mode, g)
    if sid == "hook" or sid == "end":
        digital(ctx, 960, 1128, 0.9, "2:00")
    if sid == "phone":
        # arm + phone, blue light on face
        ctx.new_path(); ctx.move_to(300, 1070); ctx.line_to(430, 900); ctx.set_line_width(46); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(34); ctx.set_source_rgba(*C("#5a7fd6")); ctx.stroke()
        gl = cairo.LinearGradient(430, 860, HX, HY); gl.add_color_stop_rgba(0, 0.4, 0.7, 1, 0.55); gl.add_color_stop_rgba(1, 0.4, 0.7, 1, 0.0)
        ctx.new_path(); ctx.move_to(420, 830); ctx.line_to(460, 900); ctx.line_to(HX + 40, HY + 50); ctx.line_to(HX - 20, HY - 70); ctx.close_path(); ctx.set_source(gl); ctx.fill()
        phone_prop(ctx, 442, 860, -0.5)
        for q in range(3): sparkle(ctx, 500 + q * 40, 780 - q * 25, 9, 0.6 + 0.3 * math.sin(g * 4 + q))
        digital(ctx, 960, 1128, 0.9, "2:00" if lt < 1.5 else "2:47")
    elif sid == "coffee":
        k = spring((lt - 0.3) / 0.5); cup(ctx, 560, 800, 1.5 * max(k, 0.001), g)
        ctx.save(); ctx.translate(820, 560); ctx.scale(max(k, .001), max(k, .001)); ctx.new_path(); rrect(ctx, -110, -48, 220, 96, 20); fill_grad(ctx, lingrad(0, -48, 0, 48, [(0, (1, 1, 1, 1)), (1, C("#d9d4ee"))]), 6)
        text(ctx, "3 PM", 0, 0, 56, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
        if lt > 1.2:
            for q in range(6): 
                a = (g * 9 + q) % 2
                if a < 1: 
                    ctx.new_path(); ctx.move_to(HX + 60 + q * 14, HY - 70 - (q % 3) * 14); ctx.line_to(HX + 90 + q * 14, HY - 90 - (q % 3) * 14); ctx.set_line_width(6); ctx.set_source_rgba(*C("#ffd23f")); ctx.stroke()
    elif sid == "clock":
        times = ("2:03", "2:08", "2:14", "2:19"); ti = min(3, int(lt / 0.7)); k = spring((lt - 0.1) / 0.5)
        digital(ctx, 700, 650, 2.6 * max(k, 0.001), times[ti])
        for q in range(8):
            a = (q / 8) * 2 * math.pi + g * 3; ctx.new_path(); ctx.move_to(700 + 270 * math.cos(a), 650 + 160 * math.sin(a)); ctx.line_to(700 + 310 * math.cos(a), 650 + 185 * math.sin(a))
            ctx.set_line_width(7); ctx.set_source_rgba(*C("#ff4f5e", 0.5 + 0.4 * math.sin(g * 8 + q))); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    elif sid == "hot":
        tt = ease(lt / 2.0); thermo(ctx, 760, 700, 0.3 + 0.65 * tt, "#ff4f5e", 1.5)
        ctx.new_path(); ctx.rectangle(-500, -400, 2100, 2800); ctx.set_source_rgba(1, 0.4, 0.15, 0.12 * tt); ctx.fill()
        for q in range(5):
            u = ((g * 0.6) + q / 5) % 1; ctx.new_path(); ctx.move_to(HX - 60 - q * 6, HY - 40 + 90 * u); ctx.curve_to(HX - 66 - q * 6, HY - 20 + 90 * u, HX - 54 - q * 6, HY - 20 + 90 * u, HX - 60 - q * 6, HY - 40 + 90 * u)
            ctx.arc(HX - 60 - q * 6, HY - 10 + 90 * u, 7, 0, 6.3); ctx.set_source_rgba(0.5, 0.8, 1, 0.8 * (1 - u)); ctx.fill()
        text(ctx, "28°C", 760, 910 + 0, 54, C("#ff8a8a"), stroke=INK, sw=8, ink=False) if lt > 1.3 else None
    elif sid == "bedtime":
        for q in range(7):
            k = spring((lt - 0.5 - q * 0.22) / 0.4); ctx.save(); ctx.translate(160 + q * 120, 620); ctx.scale(max(k, .001), max(k, .001))
            ctx.new_path(); rrect(ctx, -48, -66, 96, 132, 14); fill_grad(ctx, lingrad(0, -66, 0, 66, [(0, (1, 1, 1, 1)), (1, C("#dcd6f4"))]), 5)
            ctx.new_path(); rrect(ctx, -48, -66, 96, 30, 14); ctx.set_source_rgba(*C("#6a5acd")); ctx.fill(); text(ctx, "MTWTFSS"[q], 0, -51, 20, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
            text(ctx, "10:30", 0, 4, 28, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
            if lt > 0.9 + q * 0.22: checkmark(ctx, 160 + q * 120 + 28, 570, lt - 0.9 - q * 0.22)
    elif sid == "dim":
        pk = ease((lt - 1.0) / 1.0); phone_prop(ctx, lerp(442, 1010, pk), lerp(850, 1060, pk), lerp(-0.5, 0.0, pk) if False else -0.5 * (1 - pk), 1.0 - pk * 0.9)
    elif sid == "cool":
        ctx.new_path(); ctx.rectangle(-500, -400, 2100, 2800); ctx.set_source_rgba(0.3, 0.55, 1, 0.12); ctx.fill()
        thermo(ctx, 760, 700, 0.28, "#5fd0ff", 1.5); text(ctx, "18°C", 760, 910, 54, C("#8ad8ff"), stroke=INK, sw=8, ink=False) if lt > 0.6 else None
        for q in range(8):
            u = ((g * 0.3) + q / 8) % 1; ctx.new_path(); ctx.arc(220 + (q * 90) % 700, 600 + 600 * u, 4 + q % 3, 0, 6.3); ctx.set_source_rgba(0.8, 0.93, 1, 0.7 * (1 - u)); ctx.fill()
    elif sid == "breathe":
        ph = (lt - 0.5) % 6.0 if lt > 0.5 else 0.0
        if lt < 0.5: r, txt = 60, "4"
        elif ph < 1.6: r, txt = lerp(60, 180, ease(ph / 1.6)), "in 4"
        elif ph < 3.2: r, txt = 180, "hold 7"
        else: r, txt = lerp(180, 60, ease((ph - 3.2) / 2.8)), "out 8"
        ctx.new_path(); ctx.arc(700, 600, r, 0, 6.3); ctx.set_source_rgba(*C("#7dffa0", 0.25)); ctx.fill_preserve(); ctx.set_line_width(10); ctx.set_source_rgba(*C("#7dffa0")); ctx.stroke()
        text(ctx, txt, 700, 600, 44, (1, 1, 1, 1), stroke=INK, sw=8, ink=False)
    elif sid == "week":
        zzz(ctx, HX + 40, HY - 80, g); ctx.save(); ctx.translate(700, 620); k = max(spring((lt - 0.4) / 0.5), .001); ctx.scale(k, k)
        ctx.new_path(); rrect(ctx, -130, -60, 260, 120, 26); fill_grad(ctx, lingrad(0, -60, 0, 60, [(0, (1, 1, 1, 1)), (1, C("#dcd6f4"))]), 6)
        text(ctx, "%d min" % max(1, int(8 * ease((lt - 0.6) / 1.2))), 0, -6, 58, C("#4a3fa0"), stroke=(0, 0, 0, 0), sw=0, ink=False); text(ctx, "to fall asleep", 0, 36, 22, C("#6a6f8a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
        for q in range(10): sparkle(ctx, 200 + (q * 137) % 700, 450 + (q * 91) % 500, 7 + q % 3 * 3, 0.4 + 0.4 * math.sin(g * 2 + q))
    for (txt, x, y, col, tt, size, rot) in LABELS.get(sid, []): label2(ctx, txt, x, y, col, lt - tt, size, rot)
    ctx.restore()
    if sid == "hook": hook(ctx, lt)
    if sid == "week": tag(ctx, "1 week later", lt - 0.05)
    if sid in ("bedtime", "dim", "cool") and lt < 0.22: ctx.set_source_rgba(1, 1, 1, 0.4 * (1 - lt / 0.22)); ctx.paint()
    vignette(ctx, 0.4); grain(ctx, fno)
    caption3(ctx, s, lt, y=1500)

def render_shot(i, still=None):
    s = shots[i]; surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    if still is not None:
        frame(ctx, i, still); surf.write_to_png(os.path.join(D, f"still_{i:02d}_{s['id']}_{still:.1f}.png")); return
    n = round(s["dur"] * FPS); tmp = os.path.join(D, "scenes", f"{i:02d}_tmp.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "22", "-maxrate", "9M", "-bufsize", "18M", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for f in range(n):
        frame(ctx, i, f / FPS, int(s["start"] * FPS) + f); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, os.path.join(D, "scenes", f"{i:02d}.mp4"))

if __name__ == "__main__":
    os.makedirs(os.path.join(D, "scenes"), exist_ok=True)
    if sys.argv[1] == "still":
        for a in sys.argv[2:]:
            sid, t = a.split(":"); render_shot(ORDER.index(sid), float(t))
    else:
        for a in sys.argv[2:]: render_shot(int(a))
    print("total", round(TOTAL, 2))
