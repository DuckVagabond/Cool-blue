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
PXC, PYC = 540, 1090
GOLD, GREEN, RED = C("#ffd23f"), C("#4fe07a"), C("#ff5a6a")

def bg(ctx, t, glow=(0.3, 1.0, 0.7)):
    X0, Y0, X1, Y1 = -500, -400, 1580, 2400
    ctx.set_source(lingrad(0, 0, 0, 1900, [(0, C("#0b2f33")), (0.55, C("#12534f")), (1, C("#0c3a3a"))])); ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0); ctx.fill()
    g = cairo.RadialGradient(PXC, 1000, 60, PXC, 1000, 700); g.add_color_stop_rgba(0, *glow, 0.28); g.add_color_stop_rgba(1, *glow, 0)
    ctx.set_source(g); ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0); ctx.fill()
    rg = random.Random(3)
    for i in range(30):
        x0, y0, r, sp = rg.uniform(-100, 1180), rg.uniform(0, 1900), rg.uniform(10, 40), rg.uniform(12, 34)
        y = (y0 - t * sp) % 2100 - 100; ctx.new_path(); ctx.arc(x0 + 20 * math.sin(t * 0.3 + i), y, r, 0, 6.3); ctx.set_source_rgba(1, 0.85, 0.3, 0.07); ctx.fill()
    ctx.new_path(); ell(ctx, PXC, 1260, 330, 34); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()

def coin(ctx, x, y, r, rot=0.0, sym="€"):
    ctx.save(); ctx.translate(x, y); ctx.scale(abs(math.cos(rot)) * 0.85 + 0.15, 1)
    ctx.new_path(); ctx.arc(0, 0, r, 0, 6.3); fill_grad(ctx, lingrad(-r, -r, r, r, [(0, C("#ffe680")), (1, C("#f0a500"))]), 4)
    ctx.new_path(); ctx.arc(0, 0, r * 0.72, 0, 6.3); ctx.set_line_width(2.5); ctx.set_source_rgba(0.65, 0.4, 0, 0.6); ctx.stroke()
    text(ctx, sym, 0, 0, r * 0.95, C("#a96b00"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()

def pig(ctx, x, y, s, t, mood, full=0.0, bounce=0.0):
    ctx.save(); ctx.translate(x, y - 14 * bounce * abs(math.sin(t * 6))); ctx.scale(s * (1 + 0.1 * full), s * (1 + 0.1 * full))
    pk = C("#ff9fb8"); pk2 = C("#f0698c")
    for lx in (-90, 60):
        ctx.new_path(); rrect(ctx, lx - 22, 60, 44, 70, 14); fill_grad(ctx, lingrad(0, 60, 0, 130, [(0, pk2), (1, mix(pk2, C("#000000"), 0.2))]), 5)
    ctx.new_path(); ctx.move_to(-148, -10); ctx.curve_to(-190, -30, -190, -70, -160, -60); ctx.curve_to(-140, -52, -160, -20, -150, -20); ctx.set_line_width(12); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*pk2); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    for ex, rot in ((50, 0.3), (92, -0.1)):
        ctx.save(); ctx.translate(ex, -92); ctx.rotate(rot); ctx.new_path(); ctx.move_to(-26, 6); ctx.curve_to(-20, -50, 20, -50, 28, 6); ctx.close_path(); fill_grad(ctx, lingrad(0, -50, 0, 6, [(0, pk), (1, pk2)]), 5); ctx.restore()
    ctx.new_path(); ell(ctx, 0, 0, 158, 112); fill_grad(ctx, lingrad(0, -112, 0, 112, [(0, mix(pk, (1, 1, 1, 1), 0.2)), (0.5, pk), (1, pk2)]), 7)
    ctx.new_path(); rrect(ctx, -34, -116, 68, 14, 7); ctx.set_source_rgba(*C("#7a1f3a")); ctx.fill()
    if full > 0.02:
        ctx.save(); ctx.new_path(); rrect(ctx, -34, -128, 68, 22, 7); ctx.clip(); ctx.new_path(); ctx.rectangle(-34, -128, 68, 22); ctx.set_source_rgba(*GOLD); ctx.fill(); ctx.restore()
    ctx.new_path(); ell(ctx, 150, 22, 44, 36); fill_grad(ctx, lingrad(0, -14, 0, 58, [(0, mix(pk2, (1, 1, 1, 1), 0.15)), (1, pk2)]), 6)
    for ny in (10, 36): ctx.new_path(); ell(ctx, 160, ny, 6, 9); ctx.set_source_rgba(*INK); ctx.fill()
    ex, ey = 96, -34
    if mood in ("happy", "excited"):
        ctx.new_path(); ctx.arc(ex, ey + 8, 16, math.pi * 1.1, math.pi * 1.9); ctx.set_line_width(7); ctx.set_source_rgba(*INK); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        ctx.new_path(); ctx.arc(120, 70, 24, 0.2, math.pi - 0.2); ctx.set_line_width(6); ctx.stroke(); ctx.new_path(); ell(ctx, 70, 20, 20, 12); ctx.set_source_rgba(1, 0.35, 0.45, 0.5); ctx.fill()
    else:
        ctx.new_path(); ctx.arc(ex, ey, 19, 0, 6.3); fs(ctx, (1, 1, 1, 1), 4); ctx.new_path(); ctx.arc(ex + 2, ey + 9, 9, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill()
        ctx.new_path(); ctx.move_to(ex - 26, ey - 22); ctx.line_to(ex + 20, ey - 32); ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.stroke()
        ctx.new_path(); ctx.arc(125, 84, 22, math.pi * 1.15, math.pi * 1.85); ctx.set_line_width(6); ctx.stroke()
        u = (t * 0.8) % 1; ctx.new_path(); ell(ctx, ex + 8, ey + 28 + 40 * u, 6, 10); ctx.set_source_rgba(0.5, 0.8, 1, 0.9 * (1 - u)); ctx.fill()
    ctx.restore()

def wallet(ctx, x, y, s, t, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    fl = math.sin(t * 14)
    for sg in (-1, 1):
        ctx.save(); ctx.rotate(sg * (0.5 + 0.5 * fl)); 
        for q in range(4):
            ctx.save(); ctx.rotate(sg * (-0.5 + q * 0.28)); ctx.new_path(); ell(ctx, sg * 100, 0, 70 - q * 6, 20); fill_grad(ctx, lingrad(0, -20, 0, 20, [(0, (1, 1, 1, 1)), (1, C("#d9e4f0"))]), 4); ctx.restore()
        ctx.restore()
    ctx.new_path(); rrect(ctx, -80, -52, 160, 104, 16); fill_grad(ctx, lingrad(0, -52, 0, 52, [(0, C("#b9814f")), (1, C("#7a4e28"))]), 6)
    ctx.new_path(); rrect(ctx, 20, -20, 66, 40, 10); fill_grad(ctx, lingrad(0, -20, 0, 20, [(0, C("#d9a066")), (1, C("#a9703a"))]), 5)
    ctx.new_path(); ctx.arc(58, 0, 9, 0, 6.3); fs(ctx, GOLD, 3); ctx.restore()

def card(ctx, cx, cy, w, h, k, col="#ffffff"):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(max(k, .001), max(k, .001))
    ctx.new_path(); rrect(ctx, -w / 2, -h / 2, w, h, 26); fill_grad(ctx, lingrad(0, -h / 2, 0, h / 2, [(0, C(col)), (1, mix(C(col), C("#b8c4d4"), 0.5))]), 6)

def sparkle(ctx, x, y, r, a):
    ctx.new_path(); ctx.move_to(x, y - r); ctx.curve_to(x, y, x, y, x + r, y); ctx.curve_to(x, y, x, y, x, y + r); ctx.curve_to(x, y, x, y, x - r, y); ctx.curve_to(x, y, x, y, x, y - r)
    ctx.set_source_rgba(1, 0.95, 0.6, a); ctx.fill()

def hud(ctx, val, label="SAVINGS"):
    text(ctx, label, W / 2, 214, 26, (1, 1, 1, 0.75), stroke=(0, 0, 0, 0), sw=0, ink=False)
    text(ctx, "€ {:,}".format(int(val)), W / 2, 272, 72, GOLD, stroke=INK, sw=10, ink=False)

SUBS = [("Video", "12.99", "#e8382f"), ("Music", "10.99", "#1db954"), ("Cloud", "9.99", "#2a86d1"), ("Gym", "24.99", "#a99bff"), ("Game pass", "14.99", "#ffb400")]
def savings(sid, lt, dur):
    f = lambda a, b, t0=0.0, t1=None: lerp(a, b, ease((lt - t0) / ((t1 if t1 else dur) - t0)))
    return dict(hook=12, subs=12, impulse=12, nosave=f(40, 0, 0.5, 2.0), track=0, cancel=0, split=0, auto=f(0, 250, 1.0, 2.2), wait=250, year=f(250, 1850, 0.4, 2.8), end=f(1850, 12, 0.3, dur - 0.4))[sid] if sid != "end" else f(1850, 12, 0.3, dur - 0.4)

def camera(i, lt, g):
    s = shots[i]; z = 1.2 + 0.06 * max(0, 1 - lt / 0.22) ** 2 + (0.03 * clamp(lt / s["dur"]) if s["id"] not in ("hook", "end") else 0)
    return 540 + 3 * math.sin(g * 0.9), 930 + 3 * math.cos(g * 0.7), z

def hook(ctx, lt):
    a = 1 - ease((lt - 2.5) / 0.4)
    if a <= 0: return
    ctx.save(); ctx.push_group()
    for j, (s, y, sz, col) in enumerate((("Where does", 470, 84, (1, 1, 1, 1)), ("your money go?", 585, 84, GOLD))):
        k = 0.4 + 0.6 * spring((lt + 0.4 - 0.12 * j) / 0.45)
        ctx.save(); ctx.translate(W / 2, y); ctx.scale(k, k); text(ctx, s, 5, 9, sz, (0, 0, 0, .35), stroke=(0, 0, 0, .35), sw=18, ink=False); text(ctx, s, 0, 0, sz, col, stroke=INK, sw=15, ink=False); ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()

def sublist(ctx, lt, t0, cancel_t0=None):
    k = spring((lt - t0) / 0.5); card(ctx, 540, 715, 700, 470, k)
    tot = 0.0
    for r, (nm, pr, col) in enumerate(SUBS):
        y = -170 + r * 64; kk = spring((lt - t0 - 0.3 - r * 0.25) / 0.4)
        gone = cancel_t0 is not None and lt > cancel_t0 + r * 0.45 and r != 0
        if not gone: tot += float(pr)
        ctx.save(); ctx.translate(0, y); ctx.scale(max(kk, .001), max(kk, .001))
        ctx.new_path(); ctx.arc(-290, 22, 26, 0, 6.3); fs(ctx, C(col), 4); text(ctx, nm, -50, 0, 34, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False); text(ctx, "€" + pr, 250, 0, 34, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False)
        if gone: ctx.new_path(); ctx.move_to(-330, 24); ctx.line_to(330, 24); ctx.set_line_width(8); ctx.set_source_rgba(*RED); ctx.stroke()
        ctx.restore()
    ctx.new_path(); ctx.move_to(-320, 128); ctx.line_to(320, 128); ctx.set_line_width(4); ctx.set_source_rgba(0.2, 0.2, 0.3, 0.4); ctx.stroke()
    text(ctx, "total / month", -150, 178, 30, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False); text(ctx, "€%.2f" % (tot if lt > t0 + 1.6 else 0), 230, 178, 44, RED if cancel_t0 is None or lt < cancel_t0 else GREEN, stroke=(0, 0, 0, 0), sw=0, ink=False)
    ctx.restore()

def frame(ctx, i, lt, fno=0):
    s = shots[i]; sid = s["id"]; g = s["start"] + lt; dur = s["dur"]; idx = ORDER.index(sid)
    ctx.set_source_rgb(0, 0, 0); ctx.paint()
    cx, cy, z = camera(i, lt, g)
    ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    good = sid in ("track", "cancel", "split", "auto", "wait", "year")
    bg(ctx, g, (0.3, 1.0, 0.6) if good else (1.0, 0.4, 0.4))
    mood = "happy" if sid in ("cancel", "split", "auto", "wait", "year") else "sad"
    if sid == "track": mood = "happy" if lt > 1.6 else "sad"
    full = 1.0 if sid == "year" else 0.0
    if sid in ("hook", "end"):
        u = clamp((lt - 0.3) / 2.2) if sid == "hook" else 0.0
        if sid == "end": u = clamp((lt - 0.3) / 2.0)
        wallet(ctx, lerp(640, 1000, ease(u)), lerp(600, 300, ease(u)) + 18 * math.sin(g * 5), lerp(1.2, 0.8, u), g, rot=0.2 * math.sin(g * 4) - 0.3 * u)
    if sid == "subs": sublist(ctx, lt, 0.3)
    if sid == "impulse":
        for q, (bx, bc) in enumerate(((330, "#ff6b9a"), (480, "#5fd0ff"), (760, "#a99bff"), (900, "#ffd23f"))):
            k = clamp((lt - 0.2 - q * 0.35) / 0.4); yy = lerp(300, 1150, ease(k)) 
            if k > 0:
                ctx.save(); ctx.translate(bx, yy); ctx.rotate(0.1 * math.sin(q * 2)); ctx.new_path(); ctx.move_to(-60, -80); ctx.line_to(60, -80); ctx.line_to(80, 0); ctx.line_to(-80, 0); ctx.close_path(); fill_grad(ctx, lingrad(0, -80, 0, 0, [(0, C(bc)), (1, mix(C(bc), C("#000000"), 0.25))]), 5)
                ctx.new_path(); ctx.arc(0, -90, 30, math.pi, 2 * math.pi); ctx.set_line_width(8); ctx.set_source_rgba(*INK); ctx.stroke(); ctx.restore()
        k = spring((lt - 1.0) / 0.4); ctx.save(); ctx.translate(540, 620); ctx.rotate(-0.1); ctx.scale(max(k, .001), max(k, .001))
        ctx.new_path()
        for q in range(16):
            a = q / 16 * 2 * math.pi; rr = 170 if q % 2 == 0 else 120; (ctx.move_to if q == 0 else ctx.line_to)(rr * math.cos(a), rr * 0.7 * math.sin(a))
        ctx.close_path(); fill_grad(ctx, lingrad(0, -100, 0, 100, [(0, C("#ff5a6a")), (1, C("#d9304a"))]), 6); text(ctx, "SALE -50%", 0, 0, 56, (1, 1, 1, 1), stroke=INK, sw=8, ink=False); ctx.restore()
    if sid == "nosave":
        k = spring((lt - 0.2) / 0.5); card(ctx, 540, 720, 640, 340, k)
        ctx.new_path(); rrect(ctx, -320, -180, 640, 70, 26); ctx.set_source_rgba(*C("#e8382f")); ctx.fill(); text(ctx, "DAY 30", 0, -145, 38, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
        text(ctx, "left: € {}".format(int(savings(sid, lt, dur))), 0, 0, 72, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
    if sid == "track":
        k = spring((lt - 0.3) / 0.5); card(ctx, 540, 715, 700, 470, k, "#f4f8ff")
        for r, (nm, pc, col) in enumerate((("Food", 0.7, "#ff9f43"), ("Fun", 0.9, "#a99bff"), ("Rent", 0.5, "#5fd0ff"), ("Other", 0.3, "#ff6b9a"))):
            y = -150 + r * 92; w = 460 * pc * ease((lt - 0.8 - r * 0.3) / 0.6)
            text(ctx, nm, -280, y, 30, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.new_path(); rrect(ctx, -190, y - 24, max(20, w), 48, 24); fill_grad(ctx, C(col), 4)
        ctx.restore()
        mk = spring((lt - 1.6) / 0.5); ctx.save(); ctx.translate(780, 700 + 20 * math.sin(g * 2)); ctx.scale(max(mk, .001), max(mk, .001)); ctx.new_path(); ctx.arc(0, 0, 70, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill_preserve(); ctx.set_line_width(14); ctx.set_source_rgba(*INK); ctx.stroke()
        ctx.new_path(); ctx.move_to(50, 50); ctx.line_to(110, 110); ctx.set_line_width(20); ctx.set_source_rgba(*INK); ctx.stroke(); ctx.restore()
    if sid == "cancel": sublist(ctx, lt, 0.1, 0.7)
    if sid == "split":
        k = spring((lt - 0.2) / 0.5); ctx.save(); ctx.translate(540, 720); ctx.scale(max(k, .001), max(k, .001))
        a0 = -math.pi / 2
        for j, (frac, nm, col) in enumerate(((0.5, "50% needs", "#5fd0ff"), (0.3, "30% wants", "#a99bff"), (0.2, "20% savings", "#4fe07a"))):
            pr = ease((lt - 0.5 - j * 0.5) / 0.6); a1 = a0 + 2 * math.pi * frac * pr
            ctx.new_path(); ctx.move_to(0, 0); ctx.arc(0, 0, 170, a0, a1); ctx.close_path(); fill_grad(ctx, C(col), 6)
            if pr > 0.9: am = a0 + math.pi * frac; text(ctx, nm.split(" ")[0], 95 * math.cos(am), 95 * math.sin(am), 36, (1, 1, 1, 1), stroke=INK, sw=6, ink=False)
            a0 += 2 * math.pi * frac
        ctx.restore()
    if sid == "auto":
        k = spring((lt - 0.2) / 0.5); card(ctx, 540, 700, 520, 300, k)
        ctx.new_path(); rrect(ctx, -260, -150, 520, 70, 26); ctx.set_source_rgba(*C("#2a86d1")); ctx.fill(); text(ctx, "PAYDAY", 0, -115, 38, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
        text(ctx, "+ € 250 -> savings", 0, 20, 40, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
        for q in range(6):
            u = clamp((lt - 1.0 - q * 0.22) / 0.9)
            if 0 < u < 1: coin(ctx, lerp(540, 540, u), lerp(850, 990, u * u) , 30, g * 8 + q)
    if sid == "wait":
        k = spring((lt - 0.2) / 0.5); card(ctx, 540, 715, 640, 340, k)
        ctx.new_path(); rrect(ctx, -280, -130, 190, 220, 16); ctx.set_source_rgba(*C("#cdd6e6")); ctx.fill(); text(ctx, "NEW!", -185, -20, 40, C("#e8382f"), stroke=(0, 0, 0, 0), sw=0, ink=False)
        frac = clamp((lt - 0.3) / 1.6); ctx.new_path(); ctx.arc(110, 0, 130, 0, 6.3); fill_grad(ctx, C("#fff8ee"), 5)
        ctx.new_path(); ctx.arc(110, 0, 100, -math.pi / 2, -math.pi / 2 + 2 * math.pi * frac); ctx.set_line_width(20); ctx.set_source_rgba(*C("#5fd0ff")); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        text(ctx, "%dh" % int(24 * frac), 110, 0, 66, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
    if sid == "year":
        for q, h2 in enumerate((70, 120, 190, 280, 390)):
            kk = ease((lt - 0.5 - q * 0.3) / 0.6); ctx.new_path(); rrect(ctx, 150 + q * 100, 900 - h2 * kk, 76, h2 * kk + 1, 10); fill_grad(ctx, lingrad(0, 900 - h2, 0, 900, [(0, C("#7dffa0")), (1, C("#2fb85a"))]), 4)
        for q in range(10): sparkle(ctx, 160 + (q * 137) % 760, 560 + (q * 91) % 600, 9 + q % 3 * 4, 0.5 + 0.4 * math.sin(g * 3 + q))
    if sid == "auto" and lt > 1.8: full = 0.6
    pig(ctx, PXC, PYC, 1.0, g, mood, full, 1.0 if mood == "happy" else 0.0)
    if sid == "year":
        for q in range(4):
            u = ((g * 0.7) + q / 4) % 1; coin(ctx, 480 + 50 * q, 760 + 330 * u * u, 26, g * 6 + q) if False else None
    for (txt, x, y, col, tt, size, rot) in LABELS.get(sid, []): label2(ctx, txt, x, y, col, lt - tt, size, rot)
    ctx.restore()
    hud(ctx, savings(sid, lt, dur))
    if sid == "hook": hook(ctx, lt)
    if sid == "year": tag(ctx, "1 year later", lt - 0.05)
    vignette(ctx, 0.35); grain(ctx, fno)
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
