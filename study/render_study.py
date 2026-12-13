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
DESK = 1190; BX, BY = 540, 1050

def bg(ctx, t, dark=0.0):
    X0, Y0, X1, Y1 = -500, -400, 1580, 2400
    ctx.set_source(lingrad(0, 0, 0, 1200, [(0, C("#fff3e0")), (1, C("#ffd9a8"))])); ctx.rectangle(X0, Y0, X1 - X0, DESK - Y0); ctx.fill()
    ctx.set_source_rgba(0.9, 0.55, 0.2, 0.06)
    for x in range(X0, X1, 80): ctx.rectangle(x, Y0, 30, DESK - Y0)
    ctx.fill()
    ctx.new_path(); ctx.rectangle(80, 380, 300, 210); fill_grad(ctx, lingrad(0, 380, 0, 590, [(0, C("#2f5a4a")), (1, C("#24463a"))]), 8)
    ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(4); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(110, 430); ctx.line_to(250, 430); ctx.move_to(110, 470); ctx.curve_to(150, 450, 190, 500, 240, 470); ctx.move_to(110, 520); ctx.line_to(330, 520); ctx.move_to(110, 555); ctx.line_to(220, 555); ctx.stroke()
    ctx.new_path(); ctx.move_to(870, -50); ctx.line_to(870, 300); ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.stroke()
    ctx.new_path(); ctx.move_to(800, 360); ctx.line_to(940, 360); ctx.line_to(910, 290); ctx.line_to(830, 290); ctx.close_path(); fill_grad(ctx, lingrad(800, 0, 940, 0, [(0, C("#4fa07a")), (1, C("#2f7a5a"))]), 5)
    g = cairo.RadialGradient(870, 380, 10, 870, 380, 460); g.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.45); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
    ctx.set_source(g); ctx.rectangle(X0, Y0, X1 - X0, DESK - Y0); ctx.fill()
    ctx.new_path(); ctx.rectangle(X0, DESK, X1 - X0, 30); fill_grad(ctx, lingrad(0, DESK, 0, DESK + 30, [(0, C("#d9a066")), (1, C("#b9803f"))]), 6)
    ctx.new_path(); ctx.rectangle(X0, DESK + 30, X1 - X0, Y1 - DESK); ctx.set_source(lingrad(0, DESK + 30, 0, DESK + 500, [(0, C("#a8703a")), (1, C("#7a4e28"))])); ctx.fill()
    ctx.new_path(); rrect(ctx, 60, 1250, 120, 90, 10); fill_grad(ctx, lingrad(0, 1250, 0, 1340, [(0, C("#e8e4f4")), (1, C("#b8b2d4"))]), 5)
    for k, col in enumerate(("#e8382f", "#2a86d1", "#ffd23f")):
        ctx.new_path(); ctx.move_to(90 + k * 22, 1250); ctx.line_to(80 + k * 30, 1190 - k * 8); ctx.set_line_width(9); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(*C(col)); ctx.stroke()
    if dark > 0:
        ctx.new_path(); ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0); ctx.set_source_rgba(0.04, 0.05, 0.18, dark); ctx.fill()

def brain(ctx, x, y, s, t, mood, bounce=0.0, alpha=1.0):
    ctx.save(); ctx.translate(x, y - 12 * bounce * abs(math.sin(t * 6))); ctx.scale(s, s)
    shadow(ctx, 0, 140 + 12 * bounce * abs(math.sin(t * 6)), 150, 18, 0.3)
    ctx.new_path()
    for q in range(121):
        a = q / 120 * 2 * math.pi; r = 1 + 0.045 * math.sin(7 * a + 0.4) + 0.02 * math.sin(13 * a)
        px, py = 165 * r * math.cos(a), 128 * r * math.sin(a) - 5
        (ctx.move_to if q == 0 else ctx.line_to)(px, py)
    ctx.close_path(); fill_grad(ctx, lingrad(0, -130, 0, 130, [(0, C("#ffb2c6")), (1, C("#f0698c"))]), 7)
    ctx.set_source_rgba(0.75, 0.2, 0.4, 0.45); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for (x0, y0, x1, y1, x2, y2) in ((-110, -60, -60, -110, -20, -60), (20, -70, 70, -115, 115, -55), (-120, 10, -80, -20, -50, 10), (60, 0, 100, -30, 130, 5), (-30, -100, 0, -60, 10, -105)):
        ctx.new_path(); ctx.move_to(x0, y0); ctx.curve_to(x1, y1, x1 + 20, y1 + 60, x2, y2); ctx.stroke()
    # face
    ey = 18; er = 24
    def eye(ex, kind):
        if kind == "round":
            ctx.new_path(); ctx.arc(ex, ey, er, 0, 6.3); fs(ctx, (1, 1, 1, 1), 4); ctx.new_path(); ctx.arc(ex + 4, ey + 3, 10, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill()
        elif kind == "down":
            ctx.new_path(); ctx.arc(ex, ey, er, 0, 6.3); fs(ctx, (1, 1, 1, 1), 4); ctx.new_path(); ctx.arc(ex, ey + 11, 10, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill()
        elif kind == "up":
            ctx.new_path(); ctx.arc(ex, ey, er, 0, 6.3); fs(ctx, (1, 1, 1, 1), 4); ctx.new_path(); ctx.arc(ex + 6, ey - 10, 10, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill()
        elif kind == "half":
            ctx.new_path(); ctx.arc(ex, ey, er, 0, 6.3); fs(ctx, (1, 1, 1, 1), 4); ctx.new_path(); ctx.arc(ex, ey + 8, 10, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill()
            ctx.new_path(); ctx.rectangle(ex - er - 3, ey - er - 3, 2 * er + 6, er + 4); ctx.set_source_rgba(*C("#f7819f")); ctx.fill(); ctx.new_path(); ctx.move_to(ex - er, ey - 1); ctx.line_to(ex + er, ey - 1); ctx.set_line_width(5); ctx.set_source_rgba(*INK); ctx.stroke()
        elif kind == "happy":
            ctx.new_path(); ctx.arc(ex, ey + 6, 18, math.pi * 1.1, math.pi * 1.9); ctx.set_line_width(7); ctx.set_source_rgba(*INK); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        elif kind == "dizzy":
            ctx.new_path(); ctx.arc(ex, ey, er, 0, 6.3); fs(ctx, (1, 1, 1, 1), 4); ctx.new_path()
            for q in range(40):
                a = q / 40 * 6 * math.pi + t * 8; rr = 3 + 15 * q / 40; (ctx.move_to if q == 0 else ctx.line_to)(ex + rr * math.cos(a), ey + rr * math.sin(a))
            ctx.set_line_width(3); ctx.set_source_rgba(*INK); ctx.stroke()
    kind = dict(sad="down", bored="half", tired="half", happy="happy", dizzy="dizzy", think="up", focus="round", worried="round").get(mood, "round")
    eye(-48, kind); eye(48, kind)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(7); ctx.set_source_rgba(*INK)
    if mood in ("sad", "worried"): ctx.new_path(); ctx.arc(0, 88, 24, math.pi * 1.15, math.pi * 1.85); ctx.stroke()
    elif mood in ("bored", "tired"): ctx.new_path(); ctx.move_to(-18, 70); ctx.line_to(18, 70); ctx.stroke()
    elif mood == "happy": ctx.new_path(); ctx.arc(0, 52, 28, 0.15, math.pi - 0.15); ctx.close_path(); ctx.set_source_rgba(*C("#7a1f3a")); ctx.fill_preserve(); ctx.set_source_rgba(*INK); ctx.stroke()
    elif mood == "focus": ctx.new_path(); ctx.move_to(-20, 66); ctx.curve_to(-8, 76, 8, 76, 20, 66); ctx.stroke()
    elif mood == "think": ctx.new_path(); ctx.arc(14, 70, 11, 0, 6.3); ctx.stroke()
    else: ctx.new_path(); ctx.arc(0, 75, 14, math.pi, 2 * math.pi); ctx.stroke()
    if mood in ("sad", "worried"):
        for sg in (-1, 1): ctx.new_path(); ctx.move_to(sg * 78, -22); ctx.line_to(sg * 28, -10 + 0); ctx.set_line_width(7); ctx.stroke() if False else None
        for ex, sg in ((-48, 1), (48, -1)): ctx.new_path(); ctx.move_to(ex - 26 * sg, -22 + 4); ctx.line_to(ex + 26 * sg, -22 - 10); ctx.set_line_width(7); ctx.set_source_rgba(*INK); ctx.stroke()
    if mood == "happy":
        for sg in (-1, 1): ctx.new_path(); ell(ctx, sg * 84, 48, 16, 10); ctx.set_source_rgba(1, 0.4, 0.5, 0.5); ctx.fill()
    if mood == "tired":
        for sg in (-1, 1): ctx.new_path(); ctx.arc(sg * 48, ey + 24, 20, 0.3, math.pi - 0.3); ctx.set_line_width(4); ctx.set_source_rgba(0.5, 0.2, 0.5, 0.5); ctx.stroke()
    if mood == "focus":
        ctx.new_path(); ctx.rectangle(-170, -58, 340, 20); fill_grad(ctx, C("#e8382f"), 5)
    ctx.restore()

def hud(ctx, val, t, label="MEMORY"):
    x, y, w, h = 130, 240, 820, 56
    text(ctx, label, x + 70, y - 36, 26, (0.35, 0.2, 0.1, 0.9), stroke=(0, 0, 0, 0), sw=0, ink=False)
    ctx.new_path(); rrect(ctx, x, y, w, h, 28); fill_grad(ctx, C("#fff8ee"), 6)
    v = clamp(val / 100); col = mix(mix(C("#ff4f5e"), C("#ffd23f"), clamp(v * 2)), C("#4fe07a"), clamp(v * 2 - 1))
    if v > 0.02: ctx.new_path(); rrect(ctx, x + 6, y + 6, max(40, (w - 12) * v), h - 12, 22); fill_grad(ctx, lingrad(0, y, 0, y + h, [(0, mix(col, (1, 1, 1, 1), 0.35)), (1, col)]), 3)
    text(ctx, "%d%%" % int(val), x + w - 70, y - 36, 34, mix(col, C("#222222"), 0.3), stroke=(0, 0, 0, 0), sw=0, ink=False)

def book(ctx, x, y, s, openk=1.0, col="#2a86d1", lines=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if openk > 0.98:
        for sg in (-1, 1):
            ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(sg * 130, -14); ctx.line_to(sg * 130, -112); ctx.line_to(0, -96); ctx.close_path(); fill_grad(ctx, lingrad(0, -100, sg * 130, -100, [(0, C("#e9e4d4")), (1, C("#fffdf6"))]), 5)
            if lines:
                ctx.set_source_rgba(0.3, 0.3, 0.4, 0.5); ctx.set_line_width(4)
                for k in range(5): ctx.new_path(); ctx.move_to(sg * 18, -22 - 14 * k - 4 * (1 if sg > 0 else 0)); ctx.line_to(sg * 114, -34 - 14 * k - 4 * (1 if sg > 0 else 0)); ctx.stroke()
    else:
        wd = 130 * (1 - openk) + 6
        ctx.new_path(); rrect(ctx, -wd, -108, wd * 2, 108, 8); fill_grad(ctx, lingrad(0, -108, 0, 0, [(0, C(col)), (1, mix(C(col), C("#000000"), 0.3))]), 6)
        ctx.new_path(); ctx.rectangle(-wd + 10, -90, wd * 2 - 20, 14); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    ctx.restore()

def card(ctx, cx, cy, w, h, k, col="#ffffff"):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(max(k, .001), max(k, .001))
    ctx.new_path(); rrect(ctx, -w / 2, -h / 2, w, h, 26); fill_grad(ctx, lingrad(0, -h / 2, 0, h / 2, [(0, C(col)), (1, mix(C(col), C("#c9c2dc"), 0.5))]), 6)

def sparkle(ctx, x, y, r, a):
    ctx.new_path(); ctx.move_to(x, y - r); ctx.curve_to(x, y, x, y, x + r, y); ctx.curve_to(x, y, x, y, x, y + r); ctx.curve_to(x, y, x, y, x - r, y); ctx.curve_to(x, y, x, y, x, y - r)
    ctx.set_source_rgba(1, 0.9, 0.4, a); ctx.fill()

def phone(ctx, x, y, rot, buzz=0.0):
    ctx.save(); ctx.translate(x + buzz * 4 * math.sin(buzz * 80), y); ctx.rotate(rot)
    ctx.new_path(); rrect(ctx, -44, -80, 88, 160, 14); fill_grad(ctx, lingrad(0, -80, 0, 80, [(0, C("#4a4f6a")), (1, C("#1a1c28"))]), 5)
    ctx.new_path(); rrect(ctx, -36, -70, 72, 140, 8); ctx.set_source(lingrad(0, -70, 0, 70, [(0, C("#6a5acd")), (1, C("#2a86d1"))])); ctx.fill(); ctx.restore()

def coffee(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(52, -40, 26, -1.3, 1.3); ctx.set_line_width(12); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*C("#f4efe6")); ctx.stroke()
    ctx.new_path(); ctx.move_to(-46, -80); ctx.line_to(46, -80); ctx.line_to(36, 0); ctx.curve_to(28, 10, -28, 10, -36, 0); ctx.close_path(); fill_grad(ctx, lingrad(-46, 0, 46, 0, [(0, C("#ffffff")), (1, C("#d9d2c4"))]), 5)
    for q in range(2):
        u = ((t * 0.6) + q / 2) % 1; ctx.new_path(); ctx.move_to(-12 + q * 24, -90 - 60 * u); ctx.curve_to(-26 + q * 24, -110 - 60 * u, 2 + q * 24, -125 - 60 * u, -12 + q * 24, -145 - 60 * u)
        ctx.set_line_width(7); ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - u)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()

def memval(sid, lt, dur):
    f = lambda a, b, t0=0.0, t1=None: lerp(a, b, ease((lt - t0) / ((t1 if t1 else dur) - t0)))
    if sid in ("hook", "end"): return 15 if sid == "hook" else f(95, 15, 0.2, dur - 0.5)
    if sid == "reread": return f(15, 22, 0.5, dur)
    if sid == "highlight": return 22
    if sid == "cram": return f(22, 62, 0.4, 1.6) if lt < 2.1 else f(62, 10, 2.1, 2.7)
    if sid == "recall": return f(10, 55, 0.8, 2.4)
    if sid == "space": return f(55, 80, 0.8, 3.0)
    if sid == "pomo": return f(80, 86, 0.5, dur)
    if sid == "phone": return f(86, 92, 1.0, dur)
    return 95

def camera(i, lt, g):
    s = shots[i]
    z = 1.2 + 0.06 * max(0, 1 - lt / 0.22) ** 2 + (0.03 * clamp(lt / s["dur"]) if s["id"] not in ("hook", "end") else 0)
    return 540 + 3 * math.sin(g * 0.9), 930 + 3 * math.cos(g * 0.7), z

def hook(ctx, lt):
    a = 1 - ease((lt - 2.3) / 0.4)
    if a <= 0: return
    ctx.save(); ctx.push_group()
    for j, (s, y, sz, col) in enumerate(((("You are studying"), 430, 80, C("#3a2a1a")), ("WRONG", 550, 130, C("#e8382f")))):
        k = 0.4 + 0.6 * spring((lt + 0.4 - 0.12 * j) / 0.45)
        ctx.save(); ctx.translate(W / 2, y); ctx.scale(k, k); text(ctx, s, 5, 9, sz, (0, 0, 0, .25), stroke=(0, 0, 0, .25), sw=18, ink=False); text(ctx, s, 0, 0, sz, col, stroke=(1, 1, 1, 1), sw=16, ink=True); ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()

def frame(ctx, i, lt, fno=0):
    s = shots[i]; sid = s["id"]; g = s["start"] + lt; dur = s["dur"]
    ctx.set_source_rgb(1, 1, 1); ctx.paint()
    cx, cy, z = camera(i, lt, g)
    ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    dark = 0.55 * (ease(lt / 0.5) * (1 - ease((lt - 2.1) / 0.5))) if sid == "cram" else 0.0
    bg(ctx, g, dark)
    mood = dict(hook="sad", reread="bored", highlight="worried", cram="tired", recall="think", space="focus", pomo="focus", phone="focus", result="happy", end="sad")[sid]
    if sid == "recall" and lt > 2.0: mood = "happy"
    if sid == "cram" and lt > 2.1: mood = "dizzy"
    if sid == "hook": mood = "dizzy" if lt < 1.0 else "sad"
    bx = BX
    # props
    if sid == "hook" or sid == "end":
        for k, col in enumerate(("#2a86d1", "#e8382f", "#4fa07a", "#ffd23f")):
            ctx.new_path(); rrect(ctx, 700 + (k % 2) * 10, DESK - 30 - 34 * k, 190 - k * 6, 34, 6); fill_grad(ctx, lingrad(0, 0, 0, 34, [(0, C(col)), (1, mix(C(col), C("#000000"), 0.3))]), 5)
        if sid == "hook": book(ctx, 300, DESK - 6, 0.8)
    if sid == "reread":
        book(ctx, 270, DESK - 6, 1.2)
        for q in range(2):
            a0 = g * 3 + q * math.pi; ctx.new_path(); ctx.arc(270, 1010, 150, a0, a0 + 2.2); ctx.set_line_width(14); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*C("#e8682f")); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    if sid == "highlight":
        k = spring((lt - 0.2) / 0.5); card(ctx, 540, 650, 620, 380, k)
        for r in range(8):
            y = -150 + r * 40; w = 480 - (r % 3) * 40
            ctx.new_path(); rrect(ctx, -240, y - 14, min(w, 480 * clamp((lt - 0.6 - r * 0.12) / 0.3)), 28, 6); ctx.set_source_rgba(1, 0.92, 0.2, 0.85); ctx.fill()
            ctx.new_path(); ctx.move_to(-240, y); ctx.line_to(-240 + w, y); ctx.set_line_width(5); ctx.set_source_rgba(0.2, 0.2, 0.3, 0.6); ctx.stroke()
        ctx.restore()
    if sid == "cram":
        digital_t = "2:00 AM" if lt < 2.1 else "9:00 AM"
        k = spring((lt - 0.3) / 0.5); card(ctx, 790, 640, 300, 130, k, "#1b1d28"); text(ctx, digital_t, 0, 0, 52, C("#ff4f5e") if lt < 2.1 else C("#ffd23f"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
        coffee(ctx, 800, DESK - 4, 1.2, g); book(ctx, 280, DESK - 6, 1.1)
        if lt > 2.1: 
            for q in range(5): sparkle(ctx, 300 + q * 120, 760 + 20 * math.sin(g * 4 + q), 10, 0.0)
    if sid == "recall":
        close = ease((lt - 0.2) / 0.5); book(ctx, 270, DESK - 6, 1.2, 1 - close if close < 1 else 0.0)
        if lt > 0.9:
            kk = spring((lt - 0.9) / 0.5); fl = abs(math.cos(clamp((lt - 1.5) / 0.5) * math.pi))
            ctx.save(); ctx.translate(800, 700); ctx.scale(max(kk, .001) * max(fl, 0.05), max(kk, .001)); ctx.new_path(); rrect(ctx, -110, -80, 220, 160, 18); fill_grad(ctx, lingrad(0, -80, 0, 80, [(0, C("#ffffff")), (1, C("#dcd6f4"))]), 6)
            text(ctx, "?" if lt < 1.8 else "A!", 0, 0, 90, C("#6a5acd") if lt < 1.8 else C("#2f9e5a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
    if sid == "space":
        k = spring((lt - 0.2) / 0.5); card(ctx, 540, 650, 760, 360, k)
        gx, gy, gw, gh = -330, 130, 660, 240
        ctx.new_path(); ctx.move_to(gx, gy - gh); ctx.line_to(gx, gy); ctx.line_to(gx + gw, gy); ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.stroke()
        pr = clamp((lt - 0.4) / 2.4); n = 200; ctx.new_path(); started = False
        revs = (0.18, 0.4, 0.7); level = 0.0; last = 0.0; dec = 5.0
        for q in range(n + 1):
            u = q / n
            if u > pr: break
            yv = math.exp(-dec * (u - last) * (1 - 0.35 * sum(1 for r in revs if r < u))) * (1 - level) + level
            if any(abs(u - r) < 0.003 for r in revs) and last != u: level = 0.0; last = u; yv = 1.0
            px, py = gx + gw * u, gy - gh * (0.08 + 0.9 * yv); (ctx.line_to if started else ctx.move_to)(px, py); started = True
        ctx.set_line_width(10); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*C("#2a86d1")); ctx.stroke()
        for j, (r, nm) in enumerate(((0.18, "1d"), (0.4, "3d"), (0.7, "7d"))):
            if pr > r: text(ctx, nm, gx + gw * r, gy + 34, 28, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False); checkmark(ctx, gx + gw * r, gy - gh - 14, 0.4)
        ctx.restore()
    if sid == "pomo":
        k = spring((lt - 0.2) / 0.5); ph = lt > 2.0
        ctx.save(); ctx.translate(540, 650); ctx.scale(max(k, .001), max(k, .001)); ctx.new_path(); ctx.arc(0, 0, 150, 0, 6.3); fill_grad(ctx, C("#fff8ee"), 6)
        frac = clamp(1 - (lt - 0.4) / 1.6) if not ph else clamp((lt - 2.0) / 1.0)
        ctx.new_path(); ctx.arc(0, 0, 120, -math.pi / 2, -math.pi / 2 + 2 * math.pi * frac); ctx.set_line_width(24); ctx.set_source_rgba(*(C("#e8682f") if not ph else C("#4fe07a"))); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        text(ctx, "25:00" if not ph else "5:00", 0, 0, 64, C("#3a2a1a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
        if ph: coffee(ctx, 800, DESK - 4, 1.3, g)
        else: book(ctx, 270, DESK - 6, 1.2)
    if sid == "phone":
        pk = ease((lt - 1.2) / 0.9); buzz = 1 - pk
        if lt < 2.2: phone(ctx, lerp(760, 930, pk), lerp(1070, 1130, pk) if True else 0, 0.1, buzz if lt < 1.2 else 0)
        ctx.save(); ctx.translate(930, 1010); k = spring((lt - 0.8) / 0.5); ctx.scale(max(k, .001), max(k, .001)); ctx.new_path(); rrect(ctx, -90, -150, 180, 300, 10); fill_grad(ctx, lingrad(0, -150, 0, 150, [(0, C("#9a6b45")), (1, C("#6f4a2e"))]), 6)
        ctx.new_path(); ctx.arc(52, 10, 9, 0, 6.3); fs(ctx, C("#ffd23f"), 3); text(ctx, "other room", 0, -90, 24, (1, 1, 1, 1), stroke=INK, sw=5, ink=False); ctx.restore()
        if lt < 1.2:
            for q in range(3):
                a = ease((lt - q * 0.25) / 0.2)
                if a > 0: ctx.new_path(); rrect(ctx, 640 + q * 30, 780 + q * 50 - 40, 120, 38, 12); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
        book(ctx, 270, DESK - 6, 1.2)
    if sid == "result":
        k = spring((lt - 0.4) / 0.5)
        for q, hgt in enumerate((60, 110, 170, 240)):
            kk = ease((lt - 0.8 - q * 0.25) / 0.5)
            ctx.new_path(); rrect(ctx, 640 + q * 70, 800 - hgt * kk, 50, hgt * kk + 1, 8); fill_grad(ctx, lingrad(0, 800 - hgt, 0, 800, [(0, C("#7dffa0")), (1, C("#2fb85a"))]), 4)
        text(ctx, "A+", 860, 560 + 0, 90, C("#2f9e5a"), stroke=INK, sw=8, ink=False) if lt > 1.6 else None
        for q in range(10): sparkle(ctx, 160 + (q * 137) % 760, 600 + (q * 91) % 480, 9 + q % 3 * 4, 0.5 + 0.4 * math.sin(g * 3 + q))
    # brain
    bounce = 1.0 if mood == "happy" else 0.0
    if sid == "end":
        mood = "happy" if lt < 0.4 else "sad"
    brain(ctx, bx, BY, 1.0, g, mood, bounce)
    if sid == "reread" or sid == "cram": 
        if mood in ("tired", "bored"):
            for q in range(3):
                u = ((g * 0.5) + q / 3) % 1; ctx.save(); ctx.translate(bx + 120 + 40 * u, BY - 150 - 120 * u); text(ctx, "z", 0, 0, 36 + 28 * u, C("#8a7fd0", 1 - u), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
    if sid == "highlight":
        for q in range(2): text(ctx, "?", bx + (-150 if q == 0 else 160), BY - 170 + 12 * math.sin(g * 4 + q), 70, C("#6a5acd"), stroke=INK, sw=8, ink=False)
    for (txt, x, y, col, tt, size, rot) in LABELS.get(sid, []): label2(ctx, txt, x, y, col, lt - tt, size, rot)
    ctx.restore()
    hud(ctx, memval(sid, lt, dur), g)
    if sid == "hook": hook(ctx, lt)
    if sid == "result": tag(ctx, "weeks later", lt - 0.05)
    vignette(ctx, 0.22); grain(ctx, fno)
    caption3(ctx, s, lt, y=1420)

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
