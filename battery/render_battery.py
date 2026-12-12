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
PXC, PYC, PW, PH = 540, 840, 400, 800
SWD, SHT = 368, 768

def bg(ctx, t, glow=(0.3, 0.5, 1.0), ga=0.35):
    X0, Y0, X1, Y1 = -500, -400, 1580, 2400
    ctx.set_source(lingrad(0, 0, 0, 1900, [(0, C("#0c1636")), (0.5, C("#1a2a66")), (1, C("#2a1c5a"))])); ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0); ctx.fill()
    g = cairo.RadialGradient(PXC, PYC, 80, PXC, PYC, 760); g.add_color_stop_rgba(0, *glow, ga); g.add_color_stop_rgba(1, *glow, 0)
    ctx.set_source(g); ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0); ctx.fill()
    rg = random.Random(3)
    for i in range(34):
        x0, y0, r, sp = rg.uniform(-100, 1180), rg.uniform(0, 1900), rg.uniform(10, 46), rg.uniform(14, 40)
        y = (y0 - t * sp) % 2100 - 100
        ctx.new_path(); ctx.arc(x0 + 20 * math.sin(t * 0.3 + i), y, r, 0, 6.3); ctx.set_source_rgba(*glow, 0.07); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.04); ctx.set_line_width(2)
    for k in range(-5, 20): ctx.new_path(); ctx.move_to(X0, 1500 + k * 70); ctx.line_to(X1, 1500 + k * 70); ctx.stroke()

def battery_icon(ctx, cx, cy, w, h, level, col, outline=(1, 1, 1, 1), lw=8):
    ctx.new_path(); rrect(ctx, cx - w / 2, cy - h / 2, w, h, h * 0.2); ctx.set_line_width(lw); ctx.set_source_rgba(*outline); ctx.stroke()
    ctx.new_path(); rrect(ctx, cx + w / 2 + 4, cy - h * 0.18, 14, h * 0.36, 5); ctx.set_source_rgba(*outline); ctx.fill()
    iw = (w - 2 * lw - 4) * clamp(level)
    if iw > 2:
        ctx.new_path(); rrect(ctx, cx - w / 2 + lw + 2, cy - h / 2 + lw + 2, iw, h - 2 * lw - 4, h * 0.1); ctx.set_source(lingrad(0, cy - h / 2, 0, cy + h / 2, [(0, mix(col, (1, 1, 1, 1), 0.3)), (1, col)])); ctx.fill()

def bolt(ctx, x, y, s, col="#ffe34a"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.new_path(); ctx.move_to(8, -44); ctx.line_to(-22, 6); ctx.line_to(-2, 6); ctx.line_to(-10, 44); ctx.line_to(24, -10); ctx.line_to(2, -10); ctx.close_path(); fs(ctx, C(col), 4); ctx.restore()

def phone(ctx, cx, cy, k, rot, screen_fn, shake=0.0, glow=None):
    k = max(k, 0.001)
    ctx.save(); ctx.translate(cx + shake, cy); ctx.rotate(rot); ctx.scale(k, k)
    shadow(ctx, 0, PH / 2 + 30, 240, 28, 0.35)
    ctx.new_path(); rrect(ctx, -PW / 2, -PH / 2, PW, PH, 62); fill_grad(ctx, lingrad(-PW / 2, 0, PW / 2, 0, [(0, C("#4a4f6a")), (0.15, C("#2b2f45")), (1, C("#12141f"))]), 7)
    ctx.new_path(); rrect(ctx, -PW / 2 + 5, -PH / 2 + 5, PW - 10, PH - 10, 58); ctx.set_line_width(3); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.stroke()
    ctx.save(); ctx.translate(-SWD / 2, -SHT / 2); ctx.new_path(); rrect(ctx, 0, 0, SWD, SHT, 46); ctx.clip(); screen_fn(ctx); ctx.restore()
    ctx.new_path(); rrect(ctx, -52, -PH / 2 + 24, 104, 30, 15); ctx.set_source_rgba(0.02, 0.02, 0.04, 1); ctx.fill()
    ctx.new_path(); rrect(ctx, -SWD / 2, -SHT / 2, SWD, SHT, 46); ctx.set_source(lingrad(-SWD / 2, -SHT / 2, SWD / 2, SHT / 2, [(0, (1, 1, 1, 0.12)), (0.35, (1, 1, 1, 0)), (1, (1, 1, 1, 0.03))])); ctx.fill()
    ctx.restore()

def wall(ctx, hue_top="#3a2a7a", hue_bot="#1a5a9a", dark=0.0):
    ctx.new_path(); ctx.rectangle(0, 0, SWD, SHT); ctx.set_source(lingrad(0, 0, 0, SHT, [(0, C(hue_top)), (1, C(hue_bot))])); ctx.fill()
    if dark > 0: ctx.new_path(); ctx.rectangle(0, 0, SWD, SHT); ctx.set_source_rgba(0, 0, 0, dark); ctx.fill()
def status(ctx, pct, col):
    text(ctx, "9:41", 60, 40, 22, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
    battery_icon(ctx, SWD - 70, 40, 44, 22, pct / 100, col, lw=3)
def pct_screen(ctx, pct, col, t, charging=False, tint=None, label=None):
    wall(ctx); status(ctx, pct, col)
    text(ctx, "9:41", SWD / 2, 150, 110, (1, 1, 1, 0.95), stroke=(0, 0, 0, 0), sw=0, ink=False)
    battery_icon(ctx, SWD / 2 - 8, 400, 250, 130, pct / 100, col, lw=10)
    text(ctx, "%d%%" % pct, SWD / 2, 530, 96, col, stroke=(0, 0, 0, 0), sw=0, ink=False)
    if charging: bolt(ctx, SWD / 2 - 8, 400, 1.7 + 0.06 * math.sin(t * 8))
    if label: text(ctx, label, SWD / 2, 650, 30, (1, 1, 1, 0.9), stroke=(0, 0, 0, 0), sw=0, ink=False)
    if tint: ctx.new_path(); ctx.rectangle(0, 0, SWD, SHT); ctx.set_source_rgba(*tint); ctx.fill()

def popup(ctx, k):
    k = clamp(k)
    ctx.save(); ctx.translate(SWD / 2, 80 + (1 - k) * -120); ctx.new_path(); rrect(ctx, -150, -42, 300, 84, 22); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
    ctx.new_path(); ctx.arc(-108, 0, 20, 0, 6.3); ctx.set_source_rgba(*C("#ff4f4f")); ctx.fill(); text(ctx, "!", -108, 0, 30, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
    text(ctx, "Low Battery", 24, -12, 26, C("#222633"), stroke=(0, 0, 0, 0), sw=0, ink=False); text(ctx, "1% remaining", 24, 16, 20, C("#666b7a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()

def zap(ctx, x, y, s, seed):
    r = random.Random(seed); ctx.new_path(); ctx.move_to(x, y); px, py = x, y
    for _ in range(4): px += r.uniform(-22, 22) * s; py += r.uniform(10, 26) * s; ctx.line_to(px, py)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(9 * s); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(5 * s); ctx.set_source_rgba(*C("#ffe34a")); ctx.stroke()

def cable(ctx, x0, y0, x1, y1, col="#e8eaf2"):
    ctx.new_path(); ctx.move_to(x0, y0); ctx.curve_to(x0, y0 + 160, x1 - 120, y1 + 60, x1, y1); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_width(20); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(12); ctx.set_source_rgba(*C(col)); ctx.stroke()

def pillow(ctx, cx, cy, w, h):
    ctx.new_path(); ctx.move_to(cx - w / 2, cy - h / 2 + 24); ctx.curve_to(cx - w / 4, cy - h / 2 - 22, cx + w / 4, cy - h / 2 - 22, cx + w / 2, cy - h / 2 + 24)
    ctx.curve_to(cx + w / 2 + 24, cy, cx + w / 2 + 24, cy + h / 2 - 20, cx + w / 2, cy + h / 2 - 24); ctx.curve_to(cx + w / 4, cy + h / 2 + 22, cx - w / 4, cy + h / 2 + 22, cx - w / 2, cy + h / 2 - 24)
    ctx.curve_to(cx - w / 2 - 24, cy + h / 2 - 20, cx - w / 2 - 24, cy, cx - w / 2, cy - h / 2 + 24); ctx.close_path()
    fill_grad(ctx, lingrad(0, cy - h / 2, 0, cy + h / 2, [(0, C("#fbf6ff")), (1, C("#cdbfe6"))]), 6)
    ctx.set_source_rgba(0.5, 0.4, 0.7, 0.35); ctx.set_line_width(4)
    for sx in (-1, 1): ctx.new_path(); ctx.move_to(cx + sx * (w / 2 - 14), cy - h / 2 + 30); ctx.curve_to(cx + sx * (w / 2 - 40), cy, cx + sx * (w / 2 - 40), cy + 20, cx + sx * (w / 2 - 14), cy + h / 2 - 30); ctx.stroke()

def sun(ctx, x, y, r, t):
    for q in range(10):
        ctx.save(); ctx.translate(x, y); ctx.rotate(q * math.pi / 5 + t * 0.4); ctx.new_path(); ctx.move_to(r + 12, 0); ctx.line_to(r + 36, 0); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*C("#ffb400")); ctx.stroke(); ctx.restore()
    ctx.new_path(); ctx.arc(x, y, r, 0, 6.3); fill_grad(ctx, lingrad(x, y - r, x, y + r, [(0, C("#ffe680")), (1, C("#ff9f1a"))]), 5)

def snow(ctx, x, y, r, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for q in range(3):
        ctx.save(); ctx.rotate(q * math.pi / 3); ctx.new_path(); ctx.move_to(-r, 0); ctx.line_to(r, 0); ctx.set_line_width(8); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(4); ctx.set_source_rgba(*C("#bfeaff")); ctx.stroke(); ctx.restore()
    ctx.restore()

def thermo(ctx, x, y, level, col, k=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.new_path(); rrect(ctx, -22, -150, 44, 220, 22); fs(ctx, (1, 1, 1, 1), 6); ctx.new_path(); ctx.arc(0, 90, 40, 0, 6.3); fs(ctx, C(col), 6)
    lv = 170 * level; ctx.new_path(); ctx.rectangle(-9, 70 - lv, 18, lv + 14); ctx.set_source_rgba(*C(col)); ctx.fill(); ctx.restore()

def toggle(ctx, x, y, on):
    ctx.new_path(); rrect(ctx, x - 52, y - 28, 104, 56, 28); ctx.set_source_rgba(*mix(C("#8a8fa0"), C("#34c759"), on)); ctx.fill()
    ctx.new_path(); ctx.arc(x - 24 + 48 * on, y, 24, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()

def charger(ctx, x, y, cheap=True):
    ctx.new_path(); rrect(ctx, x - 52, y - 60, 104, 120, 14); fill_grad(ctx, lingrad(x - 52, 0, x + 52, 0, [(0, C("#b9bcc6") if cheap else C("#ffffff")), (1, C("#7a7e8c") if cheap else C("#dfe3ee"))]), 5)
    for dx in (-18, 18): ctx.new_path(); ctx.rectangle(x + dx - 6, y - 90, 12, 30); fs(ctx, C("#cfd2dc"), 3)
    text(ctx, "?" if cheap else "OK", x, y, 52, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False)

def ring(ctx, x, y, r, pct, col, w=22):
    ctx.new_path(); ctx.arc(x, y, r, 0, 6.3); ctx.set_line_width(w); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * pct); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(w); ctx.set_source_rgba(*col); ctx.stroke()

def sparkle(ctx, x, y, r, a):
    ctx.new_path(); ctx.move_to(x, y - r); ctx.curve_to(x, y, x, y, x + r, y); ctx.curve_to(x, y, x, y, x, y + r); ctx.curve_to(x, y, x, y, x - r, y); ctx.curve_to(x, y, x, y, x, y - r)
    ctx.set_source_rgba(1, 1, 0.8, a); ctx.fill()

RED, GREEN, ORANGE = C("#ff4f5e"), C("#4fe07a"), C("#ff9f43")
CAM = dict(hook=(540, 905, 1.12), full=(540, 950, 1.25), zero=(540, 950, 1.25), heat=(540, 960, 1.22), cheap=(610, 960, 1.22), range=(540, 950, 1.25),
           opt=(540, 950, 1.25), cool=(540, 955, 1.22), year=(540, 950, 1.2), end=(540, 905, 1.12))
def camera(i, lt, g):
    s = shots[i]; tgt = CAM[s["id"]]; prev = CAM[shots[i - 1]["id"]] if i > 0 else tgt
    u = ease(lt / 0.6); cx, cy, z = (lerp(prev[j], tgt[j], u) for j in range(3))
    if s["id"] not in ("hook", "end"): z *= 1 + 0.04 * clamp(lt / s["dur"])
    z *= 1 + 0.05 * max(0, 1 - lt / 0.22) ** 2     # punch-in on cut
    return cx + 3 * math.sin(g * 0.9), cy + 3 * math.cos(g * 0.7), z

def hook(ctx, lt):
    a = 1 - ease((lt - 2.3) / 0.4)
    if a <= 0: return
    ctx.save(); ctx.push_group()
    for j, (s, y, sz, col) in enumerate((("STOP", 200, 140, C("#ff4f5e")), ("killing your phone battery", 330, 58, (1, 1, 1, 1)))):
        k = 0.4 + 0.6 * spring((lt + 0.4 - 0.12 * j) / 0.45)
        ctx.save(); ctx.translate(W / 2, y); ctx.scale(k, k); text(ctx, s, 5, 9, sz, (0, 0, 0, .35), stroke=(0, 0, 0, .35), sw=18, ink=False); text(ctx, s, 0, 0, sz, col, stroke=INK, sw=15, ink=False); ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()

def frame(ctx, i, lt, fno=0):
    s = shots[i]; sid = s["id"]; g = s["start"] + lt; dur = s["dur"]
    ctx.set_source_rgb(0, 0, 0); ctx.paint()
    cx, cy, z = camera(i, lt, g)
    mood = dict(hook=RED, full=ORANGE, zero=RED, heat=ORANGE, cheap=ORANGE, range=GREEN, opt=GREEN, cool=C("#5fd0ff"), year=GREEN, end=RED)[sid]
    ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    pulse = 0.35 + 0.12 * math.sin(g * 6) if sid in ("hook", "end") else 0.35
    bg(ctx, g, mood[:3], pulse)
    shake = 0.0
    if sid == "hook": 
        p = 1 if (int(g * 4) % 2 == 0) else 0.55
        shake = 3 * math.sin(g * 45)
        phone(ctx, PXC, PYC, 1, 0, lambda c: (pct_screen(c, 1, mix(RED, (1, 1, 1, 1), 1 - p), g, label="Connect charger"), popup(c, 1)), shake)
    elif sid == "full":
        pct = int(lerp(93, 100, ease(lt / 1.2))); cable(ctx, PXC, PYC + PH / 2 - 6, PXC + 160, 1560)
        phone(ctx, PXC, PYC, 1, 0, lambda c: pct_screen(c, pct, GREEN if lt < 1.5 else mix(GREEN, ORANGE, ease((lt - 1.5) / 0.6)), g, True, label="100% - still charging"))
        ctx.new_path(); ctx.arc(900, 560, 62, 0.5, 5.9); fill_grad(ctx, lingrad(870, 500, 930, 620, [(0, C("#fff3b0")), (1, C("#f6d365"))]), 5)
        ctx.new_path(); ctx.arc(924, 540, 58, 0, 6.3); ctx.set_source_rgba(*C("#16214f")); ctx.fill()
        text(ctx, "2:00 AM", 880, 680, 34, (1, 1, 1, 0.9), stroke=(0, 0, 0, 0), sw=0, ink=False)
        if lt > 1.4:
            for q in range(3): 
                a = ease((lt - 1.4 - 0.15 * q) / 0.2) * (0.5 + 0.5 * math.sin(g * 20 + q))
                if a > 0.2: zap(ctx, 330 + q * 20 if q != 1 else 770, 600 + 90 * q, 1.0, int(g * 8) + q)
    elif sid == "zero":
        pct = max(0, int(lerp(14, 0, ease((lt - 0.2) / 1.8)))); off = lt > 2.1
        def scr(c):
            if off:
                c.new_path(); c.rectangle(0, 0, SWD, SHT); c.set_source_rgba(0.02, 0.02, 0.04, 1); c.fill(); battery_icon(c, SWD / 2, SHT / 2, 200, 100, 0.0, RED, outline=RED[:3] + (0.6 + 0.4 * math.sin(g * 6),), lw=8)
            else: pct_screen(c, pct, RED if pct < 20 else ORANGE, g)
        phone(ctx, PXC, PYC, 1, 0, scr, 2 * math.sin(g * 40) if lt > 1.8 and not off else 0)
        if off: cross(ctx, PXC, PYC - 160, lt - 2.2)
    elif sid == "heat":
        tt = ease(lt / 2.2)
        phone(ctx, PXC, PYC - 20, 1, 0, lambda c: pct_screen(c, 71, ORANGE, g, True, tint=(1, 0.2, 0.1, 0.25 * tt), label="%d°C - too hot" % int(lerp(30, 46, tt))))
        pillow(ctx, PXC, 1170, 560, 190)
        for q in range(5):
            u = ((g * 0.5) + q / 5) % 1; ctx.new_path(); ctx.move_to(340 + q * 90, 1100 - 200 * u); ctx.curve_to(320 + q * 90, 1060 - 200 * u, 360 + q * 90, 1020 - 200 * u, 340 + q * 90, 980 - 200 * u)
            ctx.set_line_width(8); ctx.set_source_rgba(1, 0.45, 0.3, 0.6 * (1 - u)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        thermo(ctx, 880, 850, 0.25 + 0.7 * tt, "#ff4f5e")
        sun(ctx, 225, 520, 48, g)
    elif sid == "cheap":
        phone(ctx, PXC - 80, PYC, 0.9, 0, lambda c: pct_screen(c, 47, ORANGE, g, True, label="charging slowly..."))
        cable(ctx, PXC - 80, PYC + PH * 0.45 - 6, 860, 1150, "#b9bcc6"); charger(ctx, 880, 1190, True)
        if lt > 0.8:
            for q in range(4):
                if (int(g * 9) + q) % 2 == 0: zap(ctx, 830 + q * 28, 1070, 0.9, int(g * 9) + q)
    elif sid == "range":
        ph = (lt * 0.5) % 1.0; lev = lerp(0.2, 0.8, 0.5 - 0.5 * math.cos(ph * 2 * math.pi))
        def scr(c):
            wall(c); status(c, lev * 100, GREEN); text(c, "%d%%" % int(lev * 100), SWD / 2, 150, 120, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
            bx, by, bw, bh = 54, 260, 260, 420
            c.new_path(); rrect(c, bx, by, bw, bh, 34); c.set_line_width(10); c.set_source_rgba(1, 1, 1, 1); c.stroke()
            zy0, zy1 = by + bh * (1 - 0.8), by + bh * (1 - 0.2); c.new_path(); c.rectangle(bx + 6, zy0, bw - 12, zy1 - zy0); c.set_source_rgba(*GREEN[:3], 0.25); c.fill()
            fy = by + bh * (1 - lev); c.save(); rrect(c, bx + 10, by + 10, bw - 20, bh - 20, 26); c.clip(); c.new_path(); c.rectangle(bx, fy, bw, by + bh - fy); c.set_source(lingrad(0, fy, 0, by + bh, [(0, C("#7dffa0")), (1, GREEN)])); c.fill(); c.restore()
            for yy, tx in ((zy0, "80"), (zy1, "20")): c.new_path(); c.move_to(bx - 24, yy); c.line_to(bx + bw + 24, yy); c.set_line_width(5); c.set_source_rgba(1, 1, 1, 0.9); c.stroke(); text(c, tx, bx + bw + 4, yy - 22, 22, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
        phone(ctx, PXC, PYC, 1, 0, scr)
        for q in range(8): sparkle(ctx, 200 + (q * 97) % 680, 520 + (q * 151) % 700, 8 + q % 3 * 4, 0.5 + 0.4 * math.sin(g * 3 + q))
    elif sid == "opt":
        on = ease((lt - 1.2) / 0.35)
        def scr(c):
            wall(c, "#20273d", "#151a2b"); status(c, 60, GREEN); text(c, "Battery", SWD / 2, 120, 44, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
            c.new_path(); rrect(c, 24, 200, SWD - 48, 130, 26); c.set_source_rgba(1, 1, 1, 0.1); c.fill()
            text(c, "Optimized", 130, 244, 28, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False); text(c, "Charging", 118, 284, 28, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False); toggle(c, SWD - 86, 265, on)
            k = spring((lt - 1.4) / 0.5); c.save(); c.translate(SWD / 2, 520); c.scale(max(k, .001), max(k, .001)); c.new_path(); c.move_to(0, -110); c.curve_to(90, -90, 100, -60, 90, 10); c.curve_to(80, 80, 30, 110, 0, 130); c.curve_to(-30, 110, -80, 80, -90, 10); c.curve_to(-100, -60, -90, -90, 0, -110)
            fill_grad(c, lingrad(0, -110, 0, 130, [(0, C("#7dffa0")), (1, C("#1fb85a"))]), 6); text(c, "80%", 0, 4, 58, (1, 1, 1, 1), stroke=INK, sw=6, ink=False); c.restore()
        phone(ctx, PXC, PYC, 1, 0, scr)
        if lt > 1.5: checkmark(ctx, 800, 600, lt - 1.6)
    elif sid == "cool":
        phone(ctx, PXC, PYC, 1, 0, lambda c: (pct_screen(c, 64, GREEN, g, False, label="25°C - perfect"), c.new_path(), c.rectangle(0, 0, SWD, SHT), c.set_source_rgba(0.4, 0.75, 1, 0.12), c.fill()))
        thermo(ctx, 880, 850, 0.3, "#5fd0ff"); sun(ctx, 225, 520, 48, g); cross(ctx, 225, 520, lt - 0.6)
        for q in range(9):
            u = ((g * 0.25) + q / 9) % 1; snow(ctx, 160 + (q * 113) % 760, 450 + 900 * u, 20 + (q % 3) * 6, g + q)
    elif sid == "year":
        k1 = spring((lt - 0.2) / 0.5); k2 = spring((lt - 0.8) / 0.5); pr = ease((lt - 1.0) / 1.4)
        def mk(pct, col, name):
            def scr(c):
                wall(c, "#20273d", "#151a2b"); text(c, "Battery Health", SWD / 2, 110, 30, (1, 1, 1, 0.9), stroke=(0, 0, 0, 0), sw=0, ink=False)
                ring(c, SWD / 2, 360, 120, pct / 100 * pr, col); text(c, "%d%%" % int(pct * pr), SWD / 2, 360, 76, col, stroke=(0, 0, 0, 0), sw=0, ink=False)
                text(c, name, SWD / 2, 590, 34, (1, 1, 1, 0.95), stroke=(0, 0, 0, 0), sw=0, ink=False)
            return scr
        phone(ctx, 290, PYC, 0.78 * k1 if k1 > 0 else 0.001, 0, mk(82, RED, "old habits"))
        phone(ctx, 790, PYC, 0.78 * k2 if k2 > 0 else 0.001, 0, mk(96, GREEN, "new habits"))
        if lt > 2.2: checkmark(ctx, 790, 380, lt - 2.2)
    elif sid == "end":
        pct = max(1, int(lerp(100, 1, ease(lt / (dur - 0.3))))); col = GREEN if pct > 50 else (ORANGE if pct > 20 else RED)
        low = pct <= 1
        phone(ctx, PXC, PYC, 1, 0, lambda c: (pct_screen(c, pct, col, g, False, label="Connect charger" if low else None), popup(c, 1) if low else None), 3 * math.sin(g * 45) if low else 0)
    ctx.save()
    for (txt, x, y, col, tt, size, rot) in LABELS.get(sid, []): label2(ctx, txt, x, y, col, lt - tt, size, rot)
    ctx.restore(); ctx.restore()
    if sid == "hook": hook(ctx, lt)
    if sid == "year": tag(ctx, "1 year later", lt - 0.05)
    if sid in ("range",) and lt < 0.25: ctx.set_source_rgba(1, 1, 1, 0.55 * (1 - lt / 0.25)); ctx.paint()
    vignette(ctx, 0.35); grain(ctx, fno)
    caption3(ctx, s, lt)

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
