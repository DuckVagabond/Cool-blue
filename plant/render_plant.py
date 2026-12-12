import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "shared")); sys.path.insert(0, HERE)
os.environ.setdefault("VIDEO_DIR", HERE)
from hq import *
from script import LABELS
D = HERE
PAD, ENDPAD = 0.5, 1.5
vo = json.load(open(os.path.join(D, "vo.json")))
shots = []; t0 = 0.0
for i, v in enumerate(vo):
    d = v["dur"] + PAD + (ENDPAD if i == len(vo) - 1 else 0)
    shots.append(dict(id=v["id"], text=v["text"], vod=v["dur"], start=t0, dur=d)); t0 += d
TOTAL = t0; ORDER = [s["id"] for s in shots]
json.dump([dict(id=s["id"], start=s["start"], dur=s["dur"]) for s in shots], open(os.path.join(D, "shots.json"), "w"))

PX, SOIL, TABLE = 540, 968, 1200
C = hexc
# ---------------------------------------------------------------- room
def room(ctx, sun=0.3, t=0):
    X0, X1, Y0, Y1 = -500, 1580, -400, 2400
    ctx.set_source(lingrad(0, 0, 0, 1250, [(0, C("#f7ecdb")), (1, C("#ecdcc2"))])); ctx.rectangle(X0, Y0, X1 - X0, 1650 - Y0); ctx.fill()
    ctx.set_source_rgba(0.6, 0.45, 0.3, 0.05)
    for x in range(X0, X1, 70): ctx.rectangle(x, Y0, 26, 1650 - Y0)
    ctx.fill()
    # window
    wx, wy, ww, wh = 690, 200, 330, 430
    ctx.new_path(); ctx.rectangle(wx - 18, wy - 18, ww + 36, wh + 36); fs(ctx, C("#fbf7ee"), 6)
    ctx.new_path(); ctx.rectangle(wx, wy, ww, wh); ctx.set_source(lingrad(0, wy, 0, wy + wh, [(0, C("#8fd0f0")), (1, C("#e9f7fc"))])); ctx.fill()
    ctx.save(); ctx.rectangle(wx, wy, ww, wh); ctx.clip()
    for (cx, cy, r) in ((800, 300, 38), (835, 290, 30), (770, 305, 28), (960, 380, 30), (990, 372, 22)):
        ctx.new_path(); ctx.arc(cx + 8 * math.sin(t * 0.2 + cx), cy, r, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    ctx.new_path(); ell(ctx, wx + 80, wy + wh + 40, 260, 120); ctx.set_source(lingrad(0, wy + 320, 0, wy + wh, [(0, C("#7cc064")), (1, C("#4f9a4a"))])); ctx.fill()
    ctx.new_path(); ell(ctx, wx + 290, wy + wh + 60, 220, 110); ctx.set_source_rgba(*C("#6cb05a")); ctx.fill()
    ctx.new_path(); ctx.rectangle(wx + 200, wy + 250, 16, 100); ctx.set_source_rgba(*C("#5b3e28")); ctx.fill()
    ctx.new_path(); ctx.arc(wx + 208, wy + 230, 52, 0, 6.3); ctx.set_source_rgba(*C("#3f8a45")); ctx.fill()
    ctx.restore()
    if sun > 0.5:
        ctx.new_path(); ctx.arc(wx + 250, wy + 90, 36 + 8 * (sun - 0.5), 0, 6.3); ctx.set_source_rgba(1, 0.95, 0.6, 0.95); ctx.fill()
    ctx.new_path(); ctx.move_to(wx + ww / 2, wy); ctx.line_to(wx + ww / 2, wy + wh); ctx.move_to(wx, wy + wh / 2); ctx.line_to(wx + ww, wy + wh / 2)
    ctx.set_line_width(12); ctx.set_source_rgba(*C("#fbf7ee")); ctx.stroke_preserve(); ctx.set_line_width(3); ctx.set_source_rgba(*INK); ctx.stroke()
    ctx.new_path(); ctx.rectangle(wx - 36, wy + wh + 18, ww + 72, 26); fs(ctx, C("#fbf7ee"), 5)
    # sheer curtain
    ctx.new_path(); ctx.move_to(wx - 70, wy - 50); ctx.line_to(wx + 60, wy - 50); ctx.curve_to(wx + 30, wy + 200, wx + 90, wy + 380, wx + 50, wy + wh + 30)
    ctx.line_to(wx - 70, wy + wh + 30); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    ctx.set_source_rgba(0.8, 0.75, 0.65, 0.35); ctx.set_line_width(3)
    for k in range(4):
        ctx.new_path(); ctx.move_to(wx - 50 + k * 28, wy - 40); ctx.curve_to(wx - 40 + k * 28, wy + 200, wx - 40 + k * 26, wy + 340, wx - 55 + k * 25, wy + wh + 20); ctx.stroke()
    ctx.new_path(); ctx.rectangle(wx - 110, wy - 70, ww + 150, 20); fs(ctx, C("#6b4a2a"), 5)
    # picture
    ctx.new_path(); ctx.rectangle(80, 250, 230, 300); fs(ctx, C("#6b4a2a"), 8)
    ctx.new_path(); ctx.rectangle(100, 270, 190, 260); ctx.set_source(lingrad(0, 270, 0, 530, [(0, C("#f6c76a")), (1, C("#f08a5d"))])); ctx.fill()
    ctx.new_path(); ctx.arc(195, 380, 46, 0, 6.3); ctx.set_source_rgba(*C("#fff1c9")); ctx.fill()
    ctx.new_path(); ctx.move_to(100, 530); ctx.line_to(170, 440); ctx.line_to(230, 500); ctx.line_to(290, 450); ctx.line_to(290, 530); ctx.close_path(); ctx.set_source_rgba(*C("#4a6a8a")); ctx.fill()
    # sideboard
    shadow(ctx, 540, TABLE + 560, 520, 26, 0.25)
    ctx.new_path(); ctx.rectangle(45, TABLE, 990, 44); fs(ctx, lingrad(0, TABLE, 0, TABLE + 44, [(0, C("#d4964f")), (1, C("#b9803f"))]) if False else C("#c98f55"), 6)
    ctx.new_path(); ctx.rectangle(70, TABLE + 44, 940, 520); ctx.set_source(lingrad(0, TABLE + 44, 0, TABLE + 560, [(0, C("#e0b27a")), (1, C("#d29b62"))])); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.stroke()
    for i in range(3):
        ctx.new_path(); ctx.rectangle(95 + i * 305, TABLE + 75, 280, 450); fs(ctx, C("#e6bd8a"), 4)
        ctx.new_path(); ctx.arc(95 + i * 305 + 140, TABLE + 300, 11, 0, 6.3); fs(ctx, C("#8a5a33"), 3)
    # floor
    ctx.new_path(); ctx.rectangle(X0, 1760, X1 - X0, Y1 - 1760); ctx.set_source(lingrad(0, 1760, 0, 2100, [(0, C("#a9805a")), (1, C("#8c6a4a"))])); ctx.fill()
    ctx.set_source_rgba(0.2, 0.12, 0.05, 0.25); ctx.set_line_width(3)
    for y in (1830, 1920, 2040): ctx.new_path(); ctx.move_to(X0, y); ctx.line_to(X1, y); ctx.stroke()
    # lamp + books
    shadow(ctx, 170, TABLE + 2, 70, 10, 0.3)
    ctx.new_path(); ctx.rectangle(160, TABLE - 190, 20, 190); fs(ctx, C("#5b4a3a"), 4)
    ctx.new_path(); ell(ctx, 170, TABLE - 6, 52, 12); fs(ctx, C("#5b4a3a"), 4)
    ctx.new_path(); ctx.move_to(105, TABLE - 190); ctx.line_to(235, TABLE - 190); ctx.line_to(210, TABLE - 300); ctx.line_to(130, TABLE - 300); ctx.close_path(); fill_grad(ctx, lingrad(105, 0, 235, 0, [(0, C("#fbe3a6")), (1, C("#f4c868"))]), 5)
    for k, (cw, col) in enumerate(((150, "#3f6fb5"), (130, "#d9544d"), (160, "#4fa07a"))):
        ctx.new_path(); ctx.rectangle(940 - cw / 2, TABLE - 30 * (k + 1), cw, 30); fs(ctx, C(col), 4)
    shadow(ctx, 940, TABLE + 2, 90, 9, 0.3)

def shaft(ctx, a, t):
    if a <= 0.01: return
    g = lingrad(850, 250, 520, 1250, [(0, (1, 0.96, 0.75, 0.30 * a)), (1, (1, 0.96, 0.75, 0.0))])
    ctx.new_path(); ctx.move_to(700, 220); ctx.line_to(1020, 220); ctx.line_to(760, 1250); ctx.line_to(250, 1250); ctx.close_path(); ctx.set_source(g); ctx.fill()
def motes(ctx, a, t):
    if a <= 0.01: return
    rr = random.Random(9)
    for i in range(26):
        x0, y0, sp = rr.uniform(300, 950), rr.uniform(300, 1100), rr.uniform(0.1, 0.35)
        x = x0 + 25 * math.sin(t * sp + i) - 30 * ((t * sp * 0.2) % 1); y = y0 + 40 * math.cos(t * sp * 1.3 + i)
        ctx.new_path(); ctx.arc(x, y, rr.uniform(2, 4.5), 0, 6.3); ctx.set_source_rgba(1, 0.98, 0.85, 0.7 * a); ctx.fill()

# ---------------------------------------------------------------- plant
rr = random.Random(11)
STEMS = [(-0.80, 400, -0.8), (-0.45, 520, -0.45), (-0.12, 610, -0.15), (0.14, 580, 0.25), (0.46, 500, 0.55), (0.80, 380, 0.85), (0.0, 280, 0.0)]
LEAVES = []
for si, (th, L, c) in enumerate(STEMS):
    nl = 6 + (si % 2); 
    for k in range(nl + 2):
        new = k >= nl
        LEAVES.append(dict(stem=si, t=(0.28 + 0.72 * (k % nl + 1) / nl) if not new else rr.uniform(0.45, 1.0), side=1 if k % 2 else -1,
                           size=rr.uniform(64, 98) * (0.8 + 0.4 * (k % nl) / nl), sick0=rr.uniform(0.25, 1.0), new=new, delay=rr.uniform(0.05, 0.6), dead=False))
dead_ids = [i for i, l in enumerate(LEAVES) if not l["new"] and l["sick0"] > 0.66]
for i in dead_ids: LEAVES[i]["dead"] = True

def leafcol(s, new=False):
    g1, g2 = C("#2f8f46"), C("#5cbb5c")
    if new: g1, g2 = C("#7ccf4f"), C("#b5ec6a")
    if s < 0.5: return mix(g1, C("#d8c340"), s / 0.5), mix(g2, C("#ecdc68"), s / 0.5)
    return mix(C("#d8c340"), C("#8a5a2b"), (s - 0.5) / 0.5), mix(C("#ecdc68"), C("#a9703a"), (s - 0.5) / 0.5)

def leaf(ctx, x, y, ang, size, cols, k=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(size * k / 100.0, size * k / 100.0)
    ctx.new_path(); ctx.move_to(0, 0); ctx.curve_to(12, -58, 78, -66, 112, 0); ctx.curve_to(78, 66, 12, 58, 0, 0); ctx.close_path()
    ctx.set_source(lingrad(0, -60, 0, 60, [(0, cols[1]), (1, cols[0])])); ctx.fill_preserve(); ctx.set_line_width(4 / (size * k / 100.0 + 1e-6) * 1.0); ctx.set_source_rgba(*INK); ctx.stroke()
    ctx.new_path(); ctx.move_to(4, 0); ctx.line_to(100, 0)
    for u in (0.3, 0.55, 0.78):
        ctx.move_to(100 * u, 0); ctx.line_to(100 * u + 20, -34 * (1 - u * 0.5)); ctx.move_to(100 * u, 0); ctx.line_to(100 * u + 20, 34 * (1 - u * 0.5))
    ctx.set_line_width(2.2); ctx.set_source_rgba(0.05, 0.15, 0.05, 0.3); ctx.stroke()
    ctx.restore()

def plant(ctx, ox, oy, S, droop, grow, t, lt_trim=None, trim_done=False, scale=1.0):
    """S = global sickness 0..1, droop 0..1, grow 0..1.  lt_trim: local time in the trim shot (dead leaves fall)."""
    ctx.save(); ctx.translate(ox, oy); ctx.scale(scale, scale)
    pts = []
    for si, (th, L, c) in enumerate(STEMS):
        ph = si * 1.7; L2 = L * (1 + 0.28 * grow); P = [(0.0, 0.0, 0.0)]; x = y = 0.0; n = 22
        for j in range(1, n + 1):
            u = j / n
            phi = th + c * u + droop * (0.30 + 0.62 * u * u) * (1 if (th + c * 0.5) >= 0 else -1) * (1.0 if si != 6 else 0.4) + 0.025 * math.sin(t * 1.1 + ph + u * 2)
            x += math.sin(phi) * L2 / n; y -= math.cos(phi) * L2 / n; P.append((x, y, phi))
        pts.append(P)
    def at(si, u):
        P = pts[si]; f = clamp(u) * (len(P) - 1); i = min(int(f), len(P) - 2); r = f - i
        return tuple(P[i][k] + (P[i + 1][k] - P[i][k]) * r for k in range(3))
    for si, P in enumerate(pts):
        ctx.new_path(); ctx.move_to(P[0][0], P[0][1])
        for p in P[1:]: ctx.line_to(p[0], p[1])
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_line_width(15); ctx.set_source_rgba(*INK); ctx.stroke_preserve()
        ctx.set_line_width(8); ctx.set_source_rgba(*mix(C("#4a9a46"), C("#a89a3a"), S * 0.8)); ctx.stroke()
    order = sorted(range(len(LEAVES)), key=lambda i: LEAVES[i]["stem"] * 0.01 + LEAVES[i]["t"])
    for i in order:
        l = LEAVES[i]
        if l["new"]:
            kk = clamp((grow - l["delay"]) / 0.35)
            if kk <= 0: continue
            s_eff = 0.0
        else:
            kk = 1.0; s_eff = clamp(l["sick0"] * S)
        fall = 0.0
        if l["dead"]:
            if trim_done: continue
            if lt_trim is not None:
                fall = (lt_trim - (0.8 + 0.35 * dead_ids.index(i) * 0.0 + 0.13 * dead_ids.index(i))) / 0.9
                if fall >= 1: continue
        stem_t = l["t"] * (1 if not l["new"] else 1)
        x, y, phi = at(l["stem"], stem_t)
        ang = phi - math.pi / 2 + l["side"] * (0.9 - 0.4 * stem_t)
        dn = angdiff(ang, math.pi / 2) * clamp(droop * 0.55 + s_eff * 0.4)
        ang += dn + 0.05 * math.sin(t * 1.5 + i)
        cols = leafcol(s_eff, l["new"])
        if fall > 0:
            fu = clamp(fall); x += 40 * fu; y += 700 * fu * fu; ang += 2.5 * fu
            ctx.save(); ctx.push_group(); leaf(ctx, x, y, ang, l["size"], cols); ctx.pop_group_to_source(); ctx.paint_with_alpha(1 - fu ** 3); ctx.restore()
        else:
            leaf(ctx, x, y, ang, l["size"], cols, spring(kk * 1.0) if l["new"] else 1.0)
    for si, P in enumerate(pts):    # terminal leaf
        x, y, phi = P[-1]; ang = phi - math.pi / 2
        s_eff = clamp(0.4 * S + 0.2 * droop)
        leaf(ctx, x, y, ang + angdiff(ang, math.pi / 2) * droop * 0.35, 90, leafcol(s_eff * (0.2 if grow > 0.5 else 1)))
    ctx.restore()
    return at

# ---------------------------------------------------------------- pots
def pot(ctx, cx, rim, bottom, fresh=False, k=1.0, saucer=False):
    wt, wb = 150, 105
    if saucer:
        ctx.new_path(); ell(ctx, cx, bottom + 8, wb + 40, 18); fill_grad(ctx, lingrad(cx - 150, 0, cx + 150, 0, [(0, C("#cfc6b8")), (1, C("#a49a8a"))]), 5)
    shadow(ctx, cx + 20, bottom + 10, wt + 60, 16, 0.3)
    body = [("#f0ebe0", "#c9c0ae") if fresh else ("#d9784a", "#a64a26")][0]
    ctx.new_path(); ctx.move_to(cx - wt + 12, rim + 40); ctx.line_to(cx + wt - 12, rim + 40); ctx.line_to(cx + wb, bottom); ctx.line_to(cx - wb, bottom); ctx.close_path()
    fill_grad(ctx, lingrad(cx - wt, 0, cx + wt, 0, [(0, C(body[0])), (0.55, C(body[0])), (1, C(body[1]))]), 6)
    ctx.new_path(); rrect(ctx, cx - wt, rim, wt * 2, 46, 10); fill_grad(ctx, lingrad(cx - wt, 0, cx + wt, 0, [(0, C(body[0])), (1, C(body[1]))]), 6)
    ctx.new_path(); ctx.move_to(cx - wt + 30, rim + 60); ctx.line_to(cx - wb + 28, bottom - 20); ctx.set_line_width(10); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    if fresh:
        ctx.new_path(); ctx.move_to(cx - 90, rim + 110); ctx.curve_to(cx - 30, rim + 90, cx + 30, rim + 130, cx + 90, rim + 105); ctx.set_line_width(7); ctx.set_source_rgba(*C("#4a6a8a")); ctx.stroke()
    # soil top
    ctx.new_path(); ell(ctx, cx, rim + 6, wt - 24, 14); ctx.set_source_rgba(*C("#4a3020" if not fresh else "#6a4a30")); ctx.fill()

def roots_draw(ctx, cx, y0, h, rot, k=1.0, cut=0.0):
    """root mass hanging from (cx,y0). rot 0..1 turns them brown; cut removes the rotten ones"""
    rg = random.Random(4)
    for i in range(11):
        a = rg.uniform(-1, 1); L = h * rg.uniform(0.55, 1.0) * k; rotten = i % 2 == 0
        sx = cx + a * 30; col = mix(C("#efe2c4"), C("#6b4a2a"), rot if rotten else rot * 0.15)
        if rotten and cut > 0.5: L *= 0.0 if cut > 1 else 1.0
        if L <= 2: continue
        ctx.new_path(); ctx.move_to(sx, y0)
        ctx.curve_to(sx + a * 50, y0 + L * 0.35, sx + a * 80 + 25 * math.sin(i), y0 + L * 0.7, sx + a * 100 + 20 * math.sin(i * 2), y0 + L)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(9); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(*col); ctx.stroke()

def pot_cut(ctx, cx, rim, bottom, fresh, water, rot, hole, wet, roots_k, t, drain=0.0, dry_top=0.0):
    wt, wb = 150, 105; inset = 16
    shadow(ctx, cx + 20, bottom + 10, wt + 60, 16, 0.3)
    if hole:
        ctx.new_path(); ell(ctx, cx, bottom + 20, wb + 60, 18); fs(ctx, C("#cfc6b8"), 5)
    # interior
    def inner():
        ctx.new_path(); ctx.move_to(cx - wt + 12 + inset, rim + 40); ctx.line_to(cx + wt - 12 - inset, rim + 40); ctx.line_to(cx + wb - inset, bottom - inset); ctx.line_to(cx - wb + inset, bottom - inset); ctx.close_path()
    inner(); ctx.set_source(lingrad(0, rim, 0, bottom, [(0, C("#7a5a3a")), (1, C("#4a3020"))]) if wet < 0.5 else lingrad(0, rim, 0, bottom, [(0, C("#5a3d26")), (1, C("#33200f"))])); ctx.fill()
    ctx.save(); inner(); ctx.clip()
    if dry_top > 0:
        ctx.new_path(); ctx.rectangle(cx - 200, rim + 40, 400, 74); ctx.set_source_rgba(*C("#b88c5a", 0.92 * (1 - wet))); ctx.fill()
        ctx.new_path(); ctx.rectangle(cx - 200, rim + 40, 400, 74); ctx.set_source_rgba(*C("#2a1a0c", 0.6 * wet)); ctx.fill()
    random.seed(8)
    for _ in range(50):
        ctx.new_path(); ctx.arc(random.uniform(cx - 130, cx + 130), random.uniform(rim + 50, bottom - 20), random.uniform(2, 5), 0, 6.3); ctx.set_source_rgba(0, 0, 0, 0.22); ctx.fill()
    if water > 0:
        wy = bottom - inset - water * (bottom - rim - 80)
        ctx.new_path(); ctx.move_to(cx - 200, wy)
        for xx in range(-200, 201, 20): ctx.line_to(cx + xx, wy + 4 * math.sin(t * 3 + xx * 0.08))
        ctx.line_to(cx + 200, bottom); ctx.line_to(cx - 200, bottom); ctx.close_path(); ctx.set_source(lingrad(0, wy, 0, bottom, [(0, (0.35, 0.65, 0.9, 0.7)), (1, (0.2, 0.45, 0.8, 0.75))])); ctx.fill()
    ctx.restore()
    if roots_k > 0:
        ctx.save(); inner(); ctx.clip(); roots_draw(ctx, cx, rim + 36, (bottom - rim) * 0.78, rot, roots_k); ctx.restore()
    # walls
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); body = ("#f0ebe0", "#c9c0ae") if fresh else ("#d9784a", "#a64a26")
    gl = lingrad(cx - wt, 0, cx + wt, 0, [(0, C(body[0])), (1, C(body[1]))])
    for sgn in (-1, 1):
        ctx.new_path(); ctx.move_to(cx + sgn * (wt - 12), rim + 40); ctx.line_to(cx + sgn * (wt - 12 - inset), rim + 40); ctx.line_to(cx + sgn * (wb - inset), bottom - inset)
        ctx.line_to(cx + sgn * wb, bottom); ctx.close_path(); fill_grad(ctx, gl, 6)
    gap = 26 if hole else 0
    for sgn in (-1, 1):
        ctx.new_path(); ctx.rectangle(cx + (gap if sgn > 0 else -(wb - 0)), bottom - inset, (wb - gap) if sgn > 0 else (wb - gap), inset); fill_grad(ctx, gl, 5)
    ctx.new_path(); rrect(ctx, cx - wt, rim, wt * 2, 42, 10); fill_grad(ctx, gl, 6)
    if drain > 0:
        for i in range(8):
            u = ((t * 1.6) + i / 8) % 1
            ctx.new_path(); ell(ctx, cx + 8 * math.sin(i * 2.1), bottom + 6 + 40 * u * u, 4, 7); ctx.set_source_rgba(0.35, 0.65, 0.92, drain * (1 - u * 0.5)); ctx.fill()

# ---------------------------------------------------------------- props
def can(ctx, x, y, tilt, k=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(k, k)
    ctx.new_path(); ctx.arc(-95, -10, 62, math.pi * 0.55, math.pi * 1.5); ctx.set_line_width(14); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*C("#2f6fb8")); ctx.stroke()
    ctx.new_path(); ctx.move_to(70, 25); ctx.line_to(205, -85); ctx.line_to(222, -68); ctx.line_to(80, 55); ctx.close_path(); fs(ctx, C("#3a7fd0"), 5)
    ctx.new_path(); ell(ctx, 218, -78, 20, 10); ctx.save(); ctx.translate(218, -78); ctx.rotate(0.8); ctx.new_path(); ctx.rectangle(-8, -24, 16, 48); ctx.restore(); ctx.new_path(); ell(ctx, 218, -78, 16, 26); fs(ctx, C("#2f6fb8"), 5)
    ctx.new_path(); rrect(ctx, -105, -62, 190, 130, 22); fill_grad(ctx, lingrad(-105, 0, 85, 0, [(0, C("#6aa6ee")), (1, C("#2f66b0"))]), 6)
    ctx.new_path(); ctx.move_to(-85, -35); ctx.line_to(-85, 30); ctx.set_line_width(9); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()
    return x + math.cos(tilt) * 218 * k - math.sin(tilt) * -78 * k, y + math.sin(tilt) * 218 * k + math.cos(tilt) * -78 * k

def stream(ctx, x, y, yend, t, vx=60, amt=1.0):
    for i in range(18):
        u = ((t * 1.5) + i / 18) % 1
        px = x + vx * u; py = y + (yend - y) * u ** 1.5
        ctx.new_path(); ell(ctx, px, py, 5, 9); ctx.set_source_rgba(0.45, 0.75, 0.98, 0.9 * amt); ctx.fill_preserve(); ctx.set_line_width(2); ctx.set_source_rgba(0.15, 0.35, 0.65, 0.6 * amt); ctx.stroke()

def finger(ctx, tipx, tipy, k):
    ctx.save(); ctx.translate(tipx, tipy); ctx.rotate(0.35)
    ctx.new_path(); rrect(ctx, -28, -520, 56, 520, 28); fill_grad(ctx, lingrad(-28, 0, 28, 0, [(0, C("#f6cfae")), (1, C("#dc9f77"))]), 6)
    ctx.new_path(); rrect(ctx, -17, -64, 34, 52, 14); ctx.set_source_rgba(*C("#fbe3d0")); ctx.fill_preserve(); ctx.set_line_width(3); ctx.set_source_rgba(0.5, 0.3, 0.2, 0.7); ctx.stroke()
    ctx.restore()

def scissors(ctx, x, y, o, k=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k, k)
    for sg in (-1, 1):
        ctx.save(); ctx.rotate(sg * (0.06 + 0.32 * o))
        ctx.new_path(); ctx.move_to(0, -6); ctx.line_to(-14 * sg, -150); ctx.line_to(8 * sg, -6); ctx.close_path(); fill_grad(ctx, lingrad(-10, 0, 10, 0, [(0, C("#e6e9ee")), (1, C("#9aa2ad"))]), 4)
        ctx.new_path(); ell(ctx, 18 * sg, 70, 22, 34); ctx.set_line_width(14); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(8); ctx.set_source_rgba(*C("#e8382f")); ctx.stroke()
        ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(10 * sg, 40); ctx.set_line_width(8); ctx.set_source_rgba(*INK); ctx.stroke()
        ctx.restore()
    ctx.new_path(); ctx.arc(0, 0, 8, 0, 6.3); fs(ctx, C("#555d68"), 3)
    ctx.restore()

def heart(ctx, x, y, s, col="#ef5a7a"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.new_path(); ctx.move_to(0, 22); ctx.curve_to(-52, -10, -26, -52, 0, -26); ctx.curve_to(26, -52, 52, -10, 0, 22); fs(ctx, C(col), 6); ctx.restore()

def sparkle(ctx, x, y, r, a):
    ctx.new_path(); ctx.move_to(x, y - r); ctx.curve_to(x, y, x, y, x + r, y); ctx.curve_to(x, y, x, y, x, y + r); ctx.curve_to(x, y, x, y, x - r, y); ctx.curve_to(x, y, x, y, x, y - r)
    ctx.set_source_rgba(1, 1, 0.75, a); ctx.fill()

# ---------------------------------------------------------------- timeline
SICK = dict(hook=(1, 1), yellow=(1, 1), mistake=(1, 1), check=(1, 1), unpot=(1, 1), pot=(1, .9), trim=(.9, .65), light=(.65, .5), water=(.5, .38), weeks=(.38, 0), lush=(0, 0), end=(0, 0))
DROOP = dict(hook=(1, 1), yellow=(1, 1), mistake=(1, 1), check=(1, 1), unpot=(1, 1), pot=(1, .85), trim=(.85, .6), light=(.6, .4), water=(.4, .25), weeks=(.25, 0), lush=(0, 0), end=(0, 0))
def tl(tab, sid, lt, dur):
    a, b = tab[sid]; return lerp(a, b, ease(lt / max(dur, 0.1)))
CAM = dict(hook=(540, 900, 1.0), yellow=(540, 700, 1.5), mistake=(540, 1010, 1.65), check=(540, 1060, 1.8), unpot=(540, 940, 1.45), pot=(540, 1050, 1.6),
           trim=(540, 640, 1.4), light=(640, 720, 1.3), water=(540, 1040, 1.5), weeks=(540, 800, 1.15), lush=(540, 830, 1.0), end=(540, 900, 1.1))
def camera(i, lt, g):
    s = shots[i]; tgt = CAM[s["id"]]; prev = CAM[shots[i - 1]["id"]] if i > 0 else tgt
    u = ease(lt / 0.7); cx, cy, z = (lerp(prev[j], tgt[j], u) for j in range(3))
    z *= 1 + 0.04 * clamp(lt / s["dur"])
    return cx + 3 * math.sin(g * 0.9), cy + 3 * math.cos(g * 0.7), z * (1 + 0.003 * math.sin(g * 0.6))

def hook(ctx, lt):
    a = ease(lt / 0.25) * (1 - ease((lt - 2.5) / 0.4))
    if a <= 0: return
    ctx.save(); ctx.push_group()
    for j, (s, y, sz, col) in enumerate((("You are killing", 250, 86, (1, 1, 1, 1)), ("your plant", 355, 112, C("#ffd23f")), ("with love", 465, 86, (1, 1, 1, 1)))):
        k = 0.4 + 0.6 * spring((lt - 0.12 * j) / 0.45)
        ctx.save(); ctx.translate(W / 2, y); ctx.scale(k, k); text(ctx, s, 5, 9, sz, (0, 0, 0, .3), stroke=(0, 0, 0, .3), sw=18, ink=False); text(ctx, s, 0, 0, sz, col, stroke=INK, sw=15, ink=False); ctx.restore()
    heart(ctx, 810, 470, 0.9 * (1 + 0.08 * math.sin(lt * 9)))
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()

def frame(ctx, i, lt, fno=0):
    s = shots[i]; sid = s["id"]; g = s["start"] + lt; idx = ORDER.index(sid); dur = s["dur"]
    def at(n): return sid == n
    def past(n): return idx > ORDER.index(n)
    ctx.set_source_rgb(1, 1, 1); ctx.paint()
    cx, cy, z = camera(i, lt, g)
    ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    sun = 0.3 + (0.7 * ease(lt / 1.0) if at("light") else (0.7 if past("light") else 0))
    room(ctx, sun, g); shaft(ctx, sun, g)
    S = tl(SICK, sid, lt, dur); DR = tl(DROOP, sid, lt, dur); GR = ease(lt / (dur * 0.9)) if at("weeks") else (1.0 if past("weeks") or at("lush") or at("end") else 0.0)
    newpot = past("unpot") and not at("unpot"); newpot = idx >= ORDER.index("pot")
    cut_shot = sid in ("mistake", "check", "unpot", "pot", "water")
    rim, bottom = SOIL - 8, TABLE - 8
    if sid == "mistake":
        wl = 0.55 * ease((lt - 0.8) / 2.0); rot = ease((lt - 1.0) / 2.5)
        pot_cut(ctx, PX, rim, bottom, False, wl, rot, False, 1.0, 1.0, g)
        bx, by = can(ctx, 760, 600, 0.55 * ease(lt / 0.5) , 1.0)
        if lt > 0.5: stream(ctx, bx, by, rim + 30, g, vx=-50, amt=ease((lt - 0.5) / 0.2))
        plant(ctx, PX, SOIL - 4, 1, 1, 0, g)
    elif sid == "check":
        pot_cut(ctx, PX, rim, bottom, False, 0.55, 1.0, False, 1.0, 1.0, g)
        fy = lerp(780, 1085, ease((lt - 0.3) / 0.7)); fx = lerp(640, 585, ease((lt - 0.3) / 0.7))
        plant(ctx, PX, SOIL - 4, 1, 1, 0, g)
        finger(ctx, fx, fy, 1.0)
    elif sid == "unpot":
        lift = ease((lt - 0.2) / 0.9); cutp = ease((lt - 1.7) / 0.9) * 1.4
        pot_cut(ctx, PX, rim, bottom, False, 0.0, 1.0, False, 1.0, 0.0, g)
        oy = SOIL - 4 - 300 * lift
        plant(ctx, PX, oy, 1, 1, 0, g)
        roots_draw(ctx, PX, oy + 4, 250, 1.0, 1.0, cut=cutp)
        sc = 1.0 if lt > 1.5 else 0.0
        if lt > 1.5:
            o = abs(math.sin((lt - 1.7) * 11)) if lt < 2.7 else 0.3
            scissors(ctx, PX + 150 - 60 * clamp(lt - 1.5), oy + 150, o, 0.9, rot=1.9)
    elif sid == "pot":
        fall = ease((lt - 0.3) / 0.9); oy = lerp(SOIL - 300, SOIL - 4, fall)
        pot_cut(ctx, PX, rim, bottom, True, 0.0, 0.0, True, 0.0, fall, g, drain=0.0)
        plant(ctx, PX, oy, 0.9, 0.9, 0, g)
        if fall < 1: roots_draw(ctx, PX, oy + 4, 250 * (1 - fall) + 1, 0.0, 1.0)
        ctx.new_path(); ctx.move_to(PX - 150, rim + 40); ctx.line_to(PX + 150, rim + 40); ctx.set_line_width(0); ctx.stroke()
        if lt > 2.6: sparkle(ctx, PX + 90, bottom + 18, 22 * spring((lt - 2.6) / 0.4), 1.0)
    elif sid == "water":
        drainp = ease((lt - 1.4) / 0.8) * (1 - ease((lt - 3.8) / 0.6)); wet = ease((lt - 1.0) / 2.5)
        pot_cut(ctx, PX, rim, bottom, True, 0.0, 0.0, True, wet, 1.0, g, drain=drainp, dry_top=1.0)
        bx, by = can(ctx, 760, 640, 0.5 * ease((lt - 0.6) / 0.5), 1.0)
        if lt > 1.1: stream(ctx, bx, by, rim + 30, g, vx=-50, amt=ease((lt - 1.1) / 0.2) * (1 - ease((lt - 3.8) / 0.4)))
        plant(ctx, PX, SOIL - 4, S, DR, 0, g, trim_done=True)
        ctx.save(); ctx.set_source_rgba(*INK); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.new_path(); ctx.move_to(380, rim + 44); ctx.line_to(366, rim + 44); ctx.line_to(366, rim + 112); ctx.line_to(380, rim + 112); ctx.stroke(); ctx.restore()
    else:
        pot(ctx, PX, SOIL - 8, TABLE - 8, fresh=newpot, saucer=newpot)
        lt_trim = lt if at("trim") else None
        plant(ctx, PX, SOIL - 4, S, DR, GR, g, lt_trim=lt_trim, trim_done=past("trim"))
        if at("trim"):
            a = (lt - 0.6) / 0.3
            o = abs(math.sin(lt * 10)) if 0.6 < lt < 2.3 else 0.35
            tx = lerp(250, 700, ease((lt - 0.4) / 1.8)); ty = lerp(600, 520, ease((lt - 0.4) / 1.8))
            scissors(ctx, tx, ty, o, 0.9, rot=0.9)
    motes(ctx, 0.6 * sun, g)
    # light sparkles for growth
    if at("weeks") or at("lush"):
        rg = random.Random(int(g * 10)); 
        for q in range(8):
            sparkle(ctx, rg.uniform(200, 880), rg.uniform(330, 950), rg.uniform(9, 17), rg.uniform(0.4, 0.9) * (clamp(lt / 0.6) if at("weeks") else 0.6))
    # labels (world space)
    for (txt, x, y, col, tt, size, rot) in LABELS.get(sid, []): label2(ctx, txt, x, y, col, lt - tt, size, rot)
    if sid == "check" and lt > 1.7: cross(ctx, 735, 760, lt - 1.9)
    if sid == "pot" and lt > 2.0: checkmark(ctx, 400, 1262, lt - 2.1)
    if sid == "unpot" and lt > 2.5: checkmark(ctx, 690, 1090, lt - 2.5)
    if sid == "water" and lt > 3.3: checkmark(ctx, 800, 1290, lt - 3.4)
    if sid == "light" and lt > 1.5: checkmark(ctx, 700, 420, lt - 1.6)
    ctx.restore()
    # screen overlays
    if at("weeks"): tag(ctx, "weeks later", lt - 0.05)
    if at("hook"): hook(ctx, lt)
    if sid in ("mistake", "unpot", "pot", "trim") and lt < 0.25:
        ctx.set_source_rgba(1, 1, 1, 0.55 * (1 - lt / 0.25)); ctx.paint()
    if at("end"):
        a1 = spring((lt - 0.2) / 0.5); a2 = spring((lt - 0.9) / 0.5)
        ctx.save(); ctx.translate(290, 350); ctx.scale(max(a1, .001), max(a1, .001))
        ctx.new_path(); rrect(ctx, -110, -100, 220, 200, 26); fill_grad(ctx, lingrad(0, -100, 0, 100, [(0, C("#d6ebfa")), (1, C("#9ccaee"))]), 7)
        ctx.new_path(); ctx.move_to(0, -62); ctx.curve_to(40, -10, 48, 20, 0, 50); ctx.curve_to(-48, 20, -40, -10, 0, -62); fs(ctx, C("#3a86d8"), 6); ctx.restore()
        ctx.save(); ctx.translate(290, 350); cross(ctx, 0, 0, lt - 0.5); ctx.restore()
        ctx.save(); ctx.translate(790, 350); ctx.scale(max(a2, .001), max(a2, .001))
        ctx.new_path(); rrect(ctx, -110, -100, 220, 200, 26); fill_grad(ctx, lingrad(0, -100, 0, 100, [(0, C("#fff3bf")), (1, C("#ffd96a"))]), 7)
        ctx.new_path(); ctx.arc(0, 0, 34, 0, 6.3); fs(ctx, C("#ffb400"), 6)
        for q in range(8): ctx.save(); ctx.rotate(q * math.pi / 4); ctx.new_path(); ctx.move_to(48, 0); ctx.line_to(72, 0); ctx.set_line_width(9); ctx.set_source_rgba(*C("#ffb400")); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke(); ctx.restore()
        ctx.restore()
        checkmark(ctx, 790, 350, lt - 1.2)
        label2(ctx, "daily water", 290, 500, "#e8382f", lt - 0.7, 48, 0)
        label2(ctx, "bright light", 790, 500, "#2f9e5a", lt - 1.4, 48, 0)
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
