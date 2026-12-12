import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "shared")); sys.path.insert(0, HERE)
os.environ.setdefault("VIDEO_DIR", HERE)
from hq import *
from script import LABELS
D = HERE; C = hexc
PAD, ENDPAD = 0.5, 1.5
vo = json.load(open(os.path.join(D, "vo.json")))
shots = []; t0 = 0.0
for i, v in enumerate(vo):
    d = v["dur"] + PAD + (ENDPAD if i == len(vo) - 1 else 0)
    shots.append(dict(id=v["id"], text=v["text"], vod=v["dur"], start=t0, dur=d)); t0 += d
TOTAL = t0; ORDER = [s["id"] for s in shots]
json.dump([dict(id=s["id"], start=s["start"], dur=s["dur"]) for s in shots], open(os.path.join(D, "shots.json"), "w"))
SX, SY, SW, SH = 160, 560, 760, 480      # screen rect in world
DESK = 1150

def room(ctx, t):
    X0, X1, Y0, Y1 = -500, 1580, -400, 2400
    ctx.set_source(lingrad(0, 0, 0, 1200, [(0, C("#cfd2f4")), (1, C("#e9e3fa"))])); ctx.rectangle(X0, Y0, X1 - X0, 1700 - Y0); ctx.fill()
    ctx.set_source_rgba(0.4, 0.4, 0.7, 0.06)
    for x in range(X0, X1, 60): ctx.rectangle(x, Y0, 2, 1700 - Y0)
    ctx.fill()
    # rgb strip
    g = cairo.LinearGradient(0, 0, W, 0)
    for k in range(7): g.add_color_stop_rgba(k / 6, *(lambda h: (0.5 + 0.5 * math.sin(h), 0.5 + 0.5 * math.sin(h + 2.1), 0.5 + 0.5 * math.sin(h + 4.2), 0.9))(t * 0.8 + k * 0.9))
    ctx.set_source(g); ctx.rectangle(X0 + 500, 170, W + 0, 12); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.25); ctx.rectangle(X0 + 500, 182, W, 5); ctx.fill()
    # shelf + books + poster
    ctx.new_path(); ctx.rectangle(60, 760, 230, 16); fs(ctx, C("#8a6a4a"), 5)
    for k, (cw, col) in enumerate(((22, "#e0527a"), (28, "#4a7fd0"), (20, "#f0b429"), (26, "#4fa07a"))):
        ctx.new_path(); ctx.rectangle(80 + sum(c[0] + 4 for c in ((22,), (28,), (20,))[:k]), 760 - 62, cw, 62); fs(ctx, C(col), 3.5)
    ctx.new_path(); ctx.rectangle(110, 420, 180, 240); fs(ctx, C("#fbf7ee"), 6)
    ctx.new_path(); ctx.rectangle(125, 435, 150, 210); ctx.set_source(lingrad(0, 435, 0, 645, [(0, C("#7a5af0")), (1, C("#3ac0e0"))])); ctx.fill()
    ctx.new_path(); ctx.move_to(200, 520); ctx.line_to(220, 560); ctx.line_to(262, 566); ctx.line_to(232, 594); ctx.line_to(240, 636); ctx.line_to(200, 614); ctx.line_to(160, 636); ctx.line_to(168, 594); ctx.line_to(138, 566); ctx.line_to(180, 560); ctx.close_path(); fs(ctx, C("#ffd23f"), 4)
    # desk
    shadow(ctx, 540, DESK + 560, 560, 30, 0.25)
    ctx.new_path(); ctx.rectangle(30, DESK, 1020, 46); fill_grad(ctx, lingrad(0, DESK, 0, DESK + 46, [(0, C("#d9a066")), (1, C("#b9803f"))]), 6)
    ctx.new_path(); ctx.rectangle(60, DESK + 46, 960, 520); ctx.set_source(lingrad(0, DESK + 46, 0, DESK + 560, [(0, C("#7b5a8a")), (1, C("#5a3f6a"))])); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.stroke()
    ctx.new_path(); ctx.rectangle(X0, 1760, X1 - X0, Y1 - 1760); ctx.set_source(lingrad(0, 1760, 0, 2100, [(0, C("#6b5a8a")), (1, C("#4a3d66"))])); ctx.fill()
    # monitor
    shadow(ctx, 540, DESK + 4, 200, 16, 0.3)
    ctx.new_path(); ctx.rectangle(495, 1068, 90, DESK - 1068); fill_grad(ctx, lingrad(495, 0, 585, 0, [(0, C("#4a4e60")), (1, C("#2a2d3a"))]), 5)
    ctx.new_path(); ell(ctx, 540, DESK - 6, 140, 16); fs(ctx, C("#3a3e50"), 5)
    ctx.new_path(); rrect(ctx, SX - 30, SY - 30, SW + 60, SH + 66, 24); fill_grad(ctx, lingrad(0, SY - 30, 0, SY + SH + 36, [(0, C("#3a3e52")), (1, C("#232634"))]), 7)
    # keyboard + mug
    ctx.new_path(); rrect(ctx, 270, DESK - 22, 400, 22, 8); fill_grad(ctx, lingrad(0, DESK - 22, 0, DESK, [(0, C("#e8e8f0")), (1, C("#b8bac8"))]), 4)
    ctx.new_path(); rrect(ctx, 880, DESK - 70, 64, 70, 8); fill_grad(ctx, lingrad(880, 0, 944, 0, [(0, C("#ff8fa3")), (1, C("#d9546f"))]), 5)
    ctx.new_path(); ctx.arc(950, DESK - 38, 20, -1.2, 1.2); ctx.set_line_width(7); ctx.set_source_rgba(*INK); ctx.stroke()
    for q in range(3):
        u = ((t * 0.5) + q / 3) % 1; ctx.new_path(); ctx.move_to(900 + q * 16, DESK - 80 - 60 * u); ctx.curve_to(890 + q * 16, DESK - 100 - 60 * u, 912 + q * 16, DESK - 110 - 60 * u, 902 + q * 16, DESK - 130 - 60 * u)
        ctx.set_line_width(5); ctx.set_source_rgba(1, 1, 1, 0.6 * (1 - u)); ctx.stroke()

# ---------------------------------------------------------------- screen content
def cube(ctx, x, y, w, d, h, top, k=1.0):
    ctx.save(); ctx.translate(x + w / 2, y + h); ctx.scale(k, k); ctx.translate(-(x + w / 2), -(y + h))
    ox, oy = d * 0.7, -d * 0.45
    ctx.new_path(); ctx.rectangle(x, y, w, h); fill_grad(ctx, lingrad(0, y, 0, y + h, [(0, mix(top, C("#000000"), 0.25)), (1, mix(top, C("#000000"), 0.4))]), 3)
    ctx.new_path(); ctx.move_to(x + w, y); ctx.line_to(x + w + ox, y + oy); ctx.line_to(x + w + ox, y + oy + h); ctx.line_to(x + w, y + h); ctx.close_path(); fill_grad(ctx, lingrad(0, y, 0, y + h, [(0, mix(top, C("#000000"), 0.4)), (1, mix(top, C("#000000"), 0.55))]), 3)
    ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x + w, y); ctx.line_to(x + w + ox, y + oy); ctx.line_to(x + ox, y + oy); ctx.close_path(); fill_grad(ctx, lingrad(x, y, x + w, y + oy, [(0, mix(top, (1, 1, 1, 1), 0.25)), (1, top)]), 3)
    ctx.restore()

PLATS = [(190, 372, "#6ee0a0"), (290, 346, "#ffd23f"), (390, 322, "#ff8fa3"), (490, 298, "#7fb5ff")]
def standpt(p): x, y, _ = PLATS[p]; return x + 35 + 14, y - 10

def blocky(ctx, x, y, s, t, air=0.0, flip=False, run=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(-s if flip else s, s)
    sw = math.sin(t * 14) * 10 * run
    skin, shirt, pants = C("#f3c969"), C("#e0527a"), C("#3a6fc0")
    for lx, ph in ((-9, sw), (9, -sw)):
        ctx.new_path(); ctx.rectangle(lx - 8 + (ph * 0.4 if not air else lx * 0.7), -30, 16, 30); fill_grad(ctx, lingrad(0, -30, 0, 0, [(0, pants), (1, mix(pants, C("#000000"), 0.2))]), 3)
    ctx.new_path(); ctx.rectangle(-18, -64, 36, 36); fill_grad(ctx, lingrad(0, -64, 0, -28, [(0, shirt), (1, mix(shirt, C("#000000"), 0.2))]), 3)
    for ax, sg in ((-28, -1), (28, 1)):
        ctx.new_path(); ctx.save(); ctx.translate(ax, -60); ctx.rotate(-sg * (2.4 if air else 0.15 * math.sin(t * 14 + sg) * run)); ctx.rectangle(-7, 0, 14, 32); ctx.restore(); fill_grad(ctx, lingrad(0, -60, 0, -28, [(0, skin), (1, mix(skin, C("#000000"), 0.15))]), 3)
    ctx.new_path(); rrect(ctx, -17, -98, 34, 34, 7); fill_grad(ctx, lingrad(0, -98, 0, -64, [(0, skin), (1, mix(skin, C("#000000"), 0.1))]), 3)
    for ex in (-6, 6): ctx.new_path(); ctx.arc(ex + 3, -84, 2.6, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill()
    ctx.new_path(); ctx.arc(3, -76, 7, 0.2, math.pi - 0.2); ctx.set_line_width(2.5); ctx.set_source_rgba(*INK); ctx.stroke()
    ctx.restore()

def studio_ui(ctx, base=True):
    ctx.new_path(); ctx.rectangle(0, 0, SW, SH); ctx.set_source_rgba(*C("#23262e")); ctx.fill()
    ctx.new_path(); ctx.rectangle(0, 0, SW, 44); ctx.set_source_rgba(*C("#2f333d")); ctx.fill()
    for k, nm in enumerate(("HOME", "MODEL", "VIEW", "TEST")):
        text(ctx, nm, 58 + k * 94, 22, 16, (0.85, 0.88, 0.95, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
    ctx.new_path(); ctx.rectangle(0, 44, 130, SH - 44); ctx.set_source_rgba(*C("#2b2f38")); ctx.fill()
    ctx.new_path(); ctx.rectangle(SW - 130, 44, 130, SH - 44); ctx.set_source_rgba(*C("#2b2f38")); ctx.fill()
    text(ctx, "Explorer", 65, 62, 14, (0.7, 0.75, 0.85, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
    text(ctx, "Properties", SW - 65, 62, 14, (0.7, 0.75, 0.85, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
    for k in range(5):
        ctx.new_path(); ctx.rectangle(14 + (k % 2) * 12, 84 + k * 26, 80 - (k % 3) * 14, 8); ctx.set_source_rgba(0.5, 0.55, 0.65, 0.5); ctx.fill()
        ctx.new_path(); ctx.rectangle(SW - 118, 84 + k * 26, 88, 8); ctx.set_source_rgba(0.5, 0.55, 0.65, 0.4); ctx.fill()
    ctx.save(); ctx.rectangle(130, 44, SW - 260, SH - 44); ctx.clip()
    ctx.new_path(); ctx.rectangle(130, 44, SW - 260, SH - 44); ctx.set_source(lingrad(0, 44, 0, 360, [(0, C("#6fc3f0")), (1, C("#d9f0fb"))])); ctx.fill()
    ctx.new_path(); ell(ctx, 260, 120, 50, 18); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill(); ctx.new_path(); ell(ctx, 470, 90, 60, 20); ctx.fill()
    ctx.new_path(); ctx.move_to(130, 380); ctx.line_to(630, 380); ctx.line_to(570, 296); ctx.line_to(190, 296); ctx.close_path(); ctx.set_source(lingrad(0, 296, 0, 380, [(0, C("#5fb86a")), (1, C("#4a9a56"))])); ctx.fill()
    ctx.new_path(); ctx.rectangle(130, 380, SW - 260, 120); ctx.set_source_rgba(*C("#3d7f48")); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.22); ctx.set_line_width(2)
    for k in range(1, 8):
        xa = lerp(130, 630, k / 8); xb = lerp(190, 570, k / 8); ctx.new_path(); ctx.move_to(xa, 380); ctx.line_to(xb, 296); ctx.stroke()
    for k in range(1, 4):
        yy = lerp(380, 296, k / 4); ctx.new_path(); ctx.move_to(lerp(130, 190, k / 4), yy); ctx.line_to(lerp(630, 570, k / 4), yy); ctx.stroke()
    ctx.restore()

def plats(ctx, lt, t0, step=0.3, flag=True):
    for i, (x, y, col) in enumerate(PLATS):
        k = spring((lt - t0 - i * step) / 0.5)
        if k > 0.001: cube(ctx, x, y, 70, 44, 16, C(col), k)
    if flag and lt - t0 - 0.6 > 0:
        k = max(spring((lt - t0 - 0.9) / 0.4), 0.001); x, y, _ = PLATS[1]
        ctx.save(); ctx.translate(x + 58, y - 8); ctx.scale(k, k); ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(0, -62); ctx.set_line_width(5); ctx.set_source_rgba(*INK); ctx.stroke()
        ctx.new_path(); ctx.move_to(0, -62); ctx.line_to(34, -50); ctx.line_to(0, -38); ctx.close_path(); fs(ctx, C("#e8382f"), 3); ctx.restore()

def goal(ctx):
    x, y, _ = PLATS[-1]; ctx.save(); ctx.translate(x + 62, y - 14)
    for q in range(5):
        a = -math.pi / 2 + q * 2 * math.pi / 5; b = a + math.pi / 5
        if q == 0: ctx.new_path(); ctx.move_to(22 * math.cos(a), 22 * math.sin(a))
        ctx.line_to(9 * math.cos(b), 9 * math.sin(b)); ctx.line_to(22 * math.cos(a + 2 * math.pi / 5), 22 * math.sin(a + 2 * math.pi / 5))
    ctx.close_path(); fs(ctx, C("#ffd23f"), 3); ctx.restore()

def coin(ctx, x, y, r, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(abs(math.cos(rot)) * 0.8 + 0.2, 1)
    ctx.new_path(); ctx.arc(0, 0, r, 0, 6.3); fill_grad(ctx, lingrad(-r, -r, r, r, [(0, C("#ffe680")), (1, C("#f0a500"))]), 4)
    text(ctx, "R$", 0, 0, r * 0.9, C("#a96b00"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()

def scam_page(ctx, lt, t, glitch=0.0):
    ctx.new_path(); ctx.rectangle(0, 0, SW, SH); ctx.set_source(lingrad(0, 0, 0, SH, [(0, C("#ff4f8b")), (1, C("#7a3fe0"))])); ctx.fill()
    ctx.new_path(); ctx.rectangle(0, 0, SW, 40); ctx.set_source_rgba(*C("#e8eaf0")); ctx.fill()
    ctx.new_path(); rrect(ctx, 90, 8, 480, 24, 12); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    text(ctx, "free-robux-now.xyz", 330, 20, 16, C("#e8382f"), stroke=(0, 0, 0, 0), sw=0, ink=False)
    p = 1 + 0.05 * math.sin(t * 8)
    ctx.save(); ctx.translate(SW / 2, 120); ctx.scale(p, p); text(ctx, "FREE ROBUX!!!", 0, 0, 74, C("#ffe34a"), stroke=INK, sw=14, ink=False); ctx.restore()
    for k, lab in enumerate(("username", "password")):
        ctx.new_path(); rrect(ctx, 220, 200 + k * 62, 320, 48, 10); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
        text(ctx, lab if k == 0 else "• • • • • • •", 380, 224 + k * 62, 20, C("#8a8fa0"), stroke=(0, 0, 0, 0), sw=0, ink=False)
    bp = 1 + 0.04 * math.sin(t * 9)
    ctx.save(); ctx.translate(380, 372); ctx.scale(bp, bp); ctx.new_path(); rrect(ctx, -140, -30, 280, 60, 14); fill_grad(ctx, lingrad(0, -30, 0, 30, [(0, C("#4fe07a")), (1, C("#2fb85a"))]), 5)
    text(ctx, "GENERATE", 0, 0, 30, (1, 1, 1, 1), stroke=INK, sw=6, ink=False); ctx.restore()
    coin(ctx, 90, 300, 44, t * 3); coin(ctx, 670, 280, 38, t * 3 + 1); coin(ctx, 120, 420, 28, t * 3 + 2)

def lock(ctx, x, y, s, broken):
    s = max(s, 0.001)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(0, -26, 28, math.pi, 2 * math.pi if not broken else 1.7 * math.pi); ctx.set_line_width(16); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(9); ctx.set_source_rgba(*C("#cfd4de")); ctx.stroke()
    ctx.new_path(); rrect(ctx, -44, -26, 88, 70, 12); fill_grad(ctx, lingrad(0, -26, 0, 44, [(0, C("#ffd23f")), (1, C("#e0a500"))]), 6)
    ctx.new_path(); ctx.arc(0, 4, 8, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill()
    if broken:
        ctx.new_path(); ctx.move_to(-6, -26); ctx.line_to(8, -8); ctx.line_to(-4, 6); ctx.line_to(10, 44); ctx.set_line_width(5); ctx.set_source_rgba(*INK); ctx.stroke()
    ctx.restore()

def glitch_strips(ctx, amt, t):
    rg = random.Random(int(t * 15))
    for _ in range(int(14 * amt)):
        y = rg.uniform(0, SH); h = rg.uniform(6, 28); dx = rg.uniform(-40, 40) * amt
        ctx.save(); ctx.rectangle(0, y, SW, h); ctx.clip(); ctx.translate(dx, 0)
        ctx.set_source_rgba(rg.random(), rg.random(), rg.random(), 0.35); ctx.paint(); ctx.restore()

def card(ctx, cx, cy, w, h, k):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k); ctx.new_path(); rrect(ctx, -w / 2, -h / 2, w, h, 22); fill_grad(ctx, lingrad(0, -h / 2, 0, h / 2, [(0, (1, 1, 1, 1)), (1, C("#e6e9f5"))]), 6)

def star(ctx, x, y, r, col="#ffd23f"):
    ctx.new_path()
    for q in range(10):
        a = -math.pi / 2 + q * math.pi / 5; rad = r if q % 2 == 0 else r * 0.45
        (ctx.move_to if q == 0 else ctx.line_to)(x + rad * math.cos(a), y + rad * math.sin(a))
    ctx.close_path(); fs(ctx, C(col), 4)

def sparkle(ctx, x, y, r, a):
    ctx.new_path(); ctx.move_to(x, y - r); ctx.curve_to(x, y, x, y, x + r, y); ctx.curve_to(x, y, x, y, x, y + r); ctx.curve_to(x, y, x, y, x - r, y); ctx.curve_to(x, y, x, y, x, y - r)
    ctx.set_source_rgba(1, 1, 0.75, a); ctx.fill()

def screen(ctx, sid, lt, g, idx):
    def past(n): return idx > ORDER.index(n)
    if sid in ("hook", "steals"):
        scam_page(ctx, lt, g)
        if sid == "steals":
            gl = ease((lt - 0.8) / 0.4)
            glitch_strips(ctx, gl, g)
            if lt > 0.9:
                ctx.new_path(); ctx.rectangle(0, 0, SW, SH); ctx.set_source_rgba(0.1, 0.02, 0.05, 0.7 * ease((lt - 0.9) / 0.4)); ctx.fill()
                k = spring((lt - 1.1) / 0.5); lock(ctx, 380, 190, 1.6 * k, lt > 1.7)
                ctx.save(); ctx.translate(380, 360); ctx.rotate(-0.12); ctx.scale(max(k, .001), max(k, .001)); ctx.new_path(); rrect(ctx, -250, -44, 500, 88, 10); ctx.set_line_width(10); ctx.set_source_rgba(*C("#e8382f")); ctx.stroke()
                text(ctx, "ACCOUNT STOLEN", 0, 0, 46, C("#e8382f"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
        return
    if sid == "earned":
        scam_page(ctx, lt, g); ctx.new_path(); ctx.rectangle(0, 0, SW, SH); ctx.set_source_rgba(0.05, 0.05, 0.1, 0.8 * ease(lt / 0.5)); ctx.fill()
        if lt > 0.5:
            k = spring((lt - 0.5) / 0.5); ctx.save(); ctx.translate(380, 230); ctx.scale(max(k, .001), max(k, .001))
            blocky(ctx, -130, 140, 2.0, g); coin(ctx, 150, -10 + 8 * math.sin(g * 3), 90, g * 2); ctx.restore()
        return
    if sid == "studio":
        studio_ui(ctx); k = ease(lt / 0.5)
        if lt < 0.9:
            ctx.new_path(); ctx.rectangle(0, 0, SW, SH); ctx.set_source_rgba(*C("#1a1d24", 1 - ease((lt - 0.4) / 0.5))); ctx.fill()
            text(ctx, "Roblox Studio", 380, 240, 54, (1, 1, 1, 1 - ease((lt - 0.4) / 0.5)), stroke=(0, 0, 0, 0), sw=0, ink=False)
        return
    studio_ui(ctx)
    if sid == "obby":
        plats(ctx, lt, 0.4); goal(ctx) if lt > 2.6 else None
    elif sid == "fun":
        plats(ctx, 9, 0); goal(ctx)
        n = len(PLATS); p = (lt * 0.9) % (n - 1); i = int(p); u = p - i; a, b = standpt(i), standpt(i + 1)
        x = lerp(a[0], b[0], ease(u)); y = lerp(a[1], b[1], ease(u)) - 60 * math.sin(math.pi * u)
        blocky(ctx, x, y, 0.8, g, air=u > 0.05 and u < 0.95, run=1.0)
        # timer
        ctx.new_path(); rrect(ctx, 540, 60, 80, 34, 10); ctx.set_source_rgba(0, 0, 0, 0.55); ctx.fill(); text(ctx, "0:%02d" % min(30, int(lt * 11)), 580, 77, 22, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
        for q in range(4):
            sx = 200 + q * 110; sparkle(ctx, sx + 30 * math.sin(g * 2 + q), 120 + 30 * math.cos(g * 3 + q), 8, 0.7 * clamp(lt - 1))
    elif sid in ("pass", "publish", "share", "update", "payoff", "end"):
        plats(ctx, 9, 0); goal(ctx)
        blocky(ctx, *standpt(0), 0.8, g)
        if sid == "pass":
            ctx.new_path(); ctx.rectangle(0, 0, SW, SH); ctx.set_source_rgba(0, 0, 0, 0.5 * ease(lt / 0.4)); ctx.fill()
            k = max(spring((lt - 0.4) / 0.5), 0.001); card(ctx, 380, 250, 360, 330, k)
            star(ctx, 0, -80, 52); text(ctx, "VIP Pass", 0, 0, 44, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False)
            ctx.new_path(); rrect(ctx, -90, 40, 180, 56, 28); fill_grad(ctx, lingrad(0, 40, 0, 96, [(0, C("#4fe07a")), (1, C("#2fb85a"))]), 4)
            coin(ctx, -52, 68, 20); text(ctx, "99", 22, 68, 32, (1, 1, 1, 1), stroke=INK, sw=5, ink=False)
            ctx.restore()
        if sid == "publish":
            ctx.new_path(); ctx.rectangle(0, 0, SW, SH); ctx.set_source_rgba(0, 0, 0, 0.5 * ease(lt / 0.4)); ctx.fill()
            k = max(spring((lt - 0.4) / 0.5), 0.001); card(ctx, 380, 250, 520, 360, k)
            ctx.new_path(); rrect(ctx, -230, -150, 200, 130, 12); ctx.set_source(lingrad(0, -150, 0, -20, [(0, C("#6fc3f0")), (1, C("#d9f0fb"))])); ctx.fill_preserve(); ctx.set_line_width(4); ctx.set_source_rgba(*INK); ctx.stroke()
            cube(ctx, -190, -62, 40, 24, 10, C("#6ee0a0")); cube(ctx, -130, -82, 40, 24, 10, C("#ffd23f")); cube(ctx, -70, -100, 40, 24, 10, C("#ff8fa3"))
            ti = "Speed Obby!"; n = int(clamp((lt - 1.0) / 0.9) * len(ti))
            ctx.new_path(); rrect(ctx, 10, -140, 210, 46, 10); ctx.set_source_rgba(*C("#eef0f8")); ctx.fill()
            text(ctx, ti[:n] or " ", 115, -117, 24, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False)
            pr = ease((lt - 1.8) / 1.0); ctx.new_path(); rrect(ctx, -230, 40, 460, 26, 13); ctx.set_source_rgba(*C("#dfe3f0")); ctx.fill()
            ctx.new_path(); rrect(ctx, -230, 40, max(26, 460 * pr), 26, 13); fill_grad(ctx, lingrad(-230, 0, 230, 0, [(0, C("#4fe07a")), (1, C("#2fb85a"))]), 3)
            text(ctx, "Published!" if pr >= 1 else "Publishing...", 0, 105, 28, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False)
            ctx.restore()
        if sid == "share":
            n = int(clamp((lt - 0.7) / 2.2) * 12)
            ctx.new_path(); rrect(ctx, 520, 60, 100, 36, 10); ctx.set_source_rgba(0, 0, 0, 0.6); ctx.fill(); text(ctx, "👥" if False else "%d playing" % (1 + n), 570, 78, 17, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
            for q, (txt, ax) in enumerate((("so fun!", 230), ("too hard lol", 330), ("add more!", 430))):
                k = max(spring((lt - 0.8 - q * 0.6) / 0.4), 0.001)
                ctx.save(); ctx.translate(ax, 190 - q * 6); ctx.scale(k, k); ctx.new_path(); rrect(ctx, -62, -24, 124, 44, 20); fill_grad(ctx, lingrad(0, -24, 0, 20, [(0, (1, 1, 1, 1)), (1, C("#e3e7f5"))]), 3)
                text(ctx, txt, 0, -2, 18, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
        if sid == "update":
            for q in range(4):
                k = max(spring((lt - 0.4 - q * 0.55) / 0.4), 0.001)
                ctx.save(); ctx.translate(200 + q * 120, 190); ctx.scale(k, k); ctx.new_path(); rrect(ctx, -48, -60, 96, 120, 12); fill_grad(ctx, lingrad(0, -60, 0, 60, [(0, (1, 1, 1, 1)), (1, C("#e6e9f5"))]), 4)
                ctx.new_path(); rrect(ctx, -48, -60, 96, 28, 12); ctx.set_source_rgba(*C("#e8382f")); ctx.fill(); text(ctx, "WEEK", 0, -45, 17, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
                text(ctx, str(q + 1), 0, 10, 52, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
        if sid in ("payoff", "end"):
            ctx.new_path(); ctx.rectangle(0, 0, SW, SH); ctx.set_source_rgba(0.05, 0.07, 0.12, 0.78 * ease(lt / 0.4)); ctx.fill()
            # chart
            heights = (30, 52, 40, 80, 70, 120, 150, 190)
            for q, hh in enumerate(heights):
                kk = ease((lt - 0.4 - q * 0.12) / 0.5) if sid == "payoff" else 1.0
                ctx.new_path(); rrect(ctx, 120 + q * 70, 400 - hh * kk, 48, hh * kk + 1, 6); fill_grad(ctx, lingrad(0, 400 - hh, 0, 400, [(0, C("#6ee0a0")), (1, C("#2f9e5a"))]), 3)
            tot = int(85 * ease((lt - 0.6) / 2.0)) if sid == "payoff" else 85
            text(ctx, "Creator Dashboard", 250, 78, 26, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
            coin(ctx, 290, 150, 34, g * 2 if sid == "payoff" else 0); text(ctx, "+%d" % tot, 410, 150, 70, C("#ffe34a"), stroke=(0, 0, 0, 0), sw=0, ink=False)
            if sid == "payoff" and lt > 1.0:
                k = spring((lt - 1.0) / 0.5); ctx.save(); ctx.translate(lerp(900, 590, clamp(k)), 108); ctx.new_path(); rrect(ctx, -150, -26, 300, 52, 14); fill_grad(ctx, lingrad(0, -26, 0, 26, [(0, (1, 1, 1, 1)), (1, C("#e3e7f5"))]), 4)
                text(ctx, "VIP Pass bought!", 0, 0, 22, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()

# ---------------------------------------------------------------- frame
CAM = dict(hook=(540, 820, 1.25), steals=(540, 810, 1.36), earned=(540, 810, 1.36), studio=(540, 810, 1.36), obby=(540, 810, 1.38), fun=(540, 810, 1.38), pass_=(540, 810, 1.38),
           publish=(540, 810, 1.38), share=(540, 810, 1.38), update=(540, 810, 1.38), payoff=(540, 810, 1.36), end=(540, 860, 1.1))
CAM["pass"] = CAM.pop("pass_")
def camera(i, lt, g):
    s = shots[i]; tgt = CAM[s["id"]]; prev = CAM[shots[i - 1]["id"]] if i > 0 else tgt
    u = ease(lt / 0.7); cx, cy, z = (lerp(prev[j], tgt[j], u) for j in range(3)); z *= 1 + 0.05 * clamp(lt / s["dur"])
    return cx + 3 * math.sin(g * 0.9), cy + 3 * math.cos(g * 0.7), z

def hook(ctx, lt):
    a = ease(lt / 0.25) * (1 - ease((lt - 2.3) / 0.4))
    if a <= 0: return
    ctx.save(); ctx.push_group()
    for j, (s, y, sz, col) in enumerate((("Free Robux?", 260, 100, (1, 1, 1, 1)), ("It's a SCAM", 390, 112, C("#ff4f4f")))):
        k = 0.4 + 0.6 * spring((lt - 0.14 * j) / 0.45)
        ctx.save(); ctx.translate(W / 2, y); ctx.scale(k, k); text(ctx, s, 5, 9, sz, (0, 0, 0, .3), stroke=(0, 0, 0, .3), sw=18, ink=False); text(ctx, s, 0, 0, sz, col, stroke=INK, sw=15, ink=False); ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()

def frame(ctx, i, lt, fno=0):
    s = shots[i]; sid = s["id"]; g = s["start"] + lt; idx = ORDER.index(sid)
    ctx.set_source_rgb(1, 1, 1); ctx.paint()
    cx, cy, z = camera(i, lt, g)
    ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    room(ctx, g)
    ctx.save(); ctx.new_path(); rrect(ctx, SX, SY, SW, SH, 10); ctx.clip(); ctx.translate(SX, SY); screen(ctx, sid, lt, g, idx)
    # screen glow / scanline sheen
    ctx.restore()
    ctx.new_path(); rrect(ctx, SX, SY, SW, SH, 10); ctx.set_source(lingrad(SX, SY, SX + SW, SY + SH, [(0, (1, 1, 1, 0.10)), (0.4, (1, 1, 1, 0.0)), (1, (1, 1, 1, 0.04))])); ctx.fill()
    for (txt, x, y, col, tt, size, rot) in LABELS.get(sid, []): label2(ctx, txt, x, y, col, lt - tt, size, rot)
    if sid == "payoff" and lt > 1.0:
        for q in range(7):
            u = clamp((lt - 1.0 - q * 0.2) / 1.2)
            if 0 < u < 1: coin(ctx, 540 + 220 * (q - 3) * 0.5 * u, 640 - 260 * u + 380 * u * u * 0.4, 26, g * 6 + q); 
        rg = random.Random(int(g * 10))
        for q in range(8): sparkle(ctx, rg.uniform(180, 900), rg.uniform(560, 1040), rg.uniform(9, 17), rg.uniform(0.4, 0.9))
    if sid == "pass" and lt > 2.4: checkmark(ctx, 800, 500, lt - 2.4)
    ctx.restore()
    if sid == "hook": hook(ctx, lt)
    if sid in ("steals", "earned", "studio") and lt < 0.2: ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - lt / 0.2)); ctx.paint()
    if sid == "payoff": tag(ctx, "weeks later", lt - 0.05)
    if sid == "end":
        a1 = spring((lt - 0.2) / 0.5); a2 = spring((lt - 0.9) / 0.5)
        ctx.save(); ctx.translate(290, 350); ctx.scale(max(a1, .001), max(a1, .001)); ctx.new_path(); rrect(ctx, -110, -100, 220, 200, 26); fill_grad(ctx, lingrad(0, -100, 0, 100, [(0, C("#ffd6e0")), (1, C("#ff9fb5"))]), 7)
        lock(ctx, 0, 6, 1.0, True); ctx.restore()
        ctx.save(); ctx.translate(290, 350); cross(ctx, 70, -66, lt - 0.5); ctx.restore()
        ctx.save(); ctx.translate(790, 350); ctx.scale(max(a2, .001), max(a2, .001)); ctx.new_path(); rrect(ctx, -110, -100, 220, 200, 26); fill_grad(ctx, lingrad(0, -100, 0, 100, [(0, C("#d4f5df")), (1, C("#8fe0aa"))]), 7)
        coin(ctx, 0, 0, 54); ctx.restore()
        checkmark(ctx, 880, 290, lt - 1.2)
        label2(ctx, "free generators", 290, 500, "#e8382f", lt - 0.7, 40, 0); label2(ctx, "build + earn", 790, 500, "#2f9e5a", lt - 1.4, 44, 0)
    vignette(ctx); grain(ctx, fno)
    caption2(ctx, s, lt)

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
