import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
D = os.path.abspath(os.environ["VIDEO_DIR"])      # folder holding lines.json, vo.json, config.json
from common import *
from room import room, TX0, TX1, TY0, TY1
CFG = json.load(open(os.path.join(D, "config.json")))
def T(k, default): return CFG.get("text", {}).get(k, default)

PAD, ENDPAD = 0.45, 1.4
vo = json.load(open(os.path.join(D, "vo.json")))
shots = []; t0 = 0.0
for i, v in enumerate(vo):
    d = v["dur"] + PAD + (ENDPAD if i == len(vo) - 1 else 0)
    shots.append(dict(id=v["id"], text=v["text"], vod=v["dur"], start=t0, dur=d)); t0 += d
TOTAL = t0
ORDER = [s["id"] for s in shots]
json.dump([dict(id=s["id"], start=s["start"], dur=s["dur"]) for s in shots], open(os.path.join(D, "shots.json"), "w"))
FLOOR = 1135

# ---------- rabbit ----------
def rabbit(ctx, x, y, s, t, flip=False, droop=0.0, chew=0.0, rot=0.0, body="#c4a47c", belly="#efe0c8", alpha=1.0, squash=1.0, eyes_closed=False):
    if alpha <= 0: return
    ctx.save()
    if alpha < 1: ctx.push_group()
    ctx.translate(x, y); ctx.rotate(rot); ctx.scale(-s if flip else s, s * squash)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    bc, bl = hexc(body), hexc(belly); dark = hexc(body); dark = tuple(c * 0.82 for c in dark[:3]) + (1,)
    # ears (behind head)
    for k, (bx, off) in enumerate(((52, 0.0), (74, 0.22))):
        ang = lerp(-1.75 + off + 0.06 * math.sin(t * 1.3 + k), 2.5 + off * 0.3, droop)
        ctx.save(); ctx.translate(bx, -128); ctx.rotate(ang)
        ctx.new_path(); ell(ctx, 48, 0, 52, 17); fs(ctx, dark if k == 0 else bc, 4.5)
        ctx.new_path(); ell(ctx, 48, 0, 36, 8); ctx.set_source_rgba(*hexc("#f2a7b0")); ctx.fill()
        ctx.restore()
    # hind foot, body, haunch
    ctx.new_path(); ell(ctx, -52, -9, 58, 17); fs(ctx, bc, 4.5)
    ctx.new_path(); ell(ctx, 0, -62, 92, 58); fs(ctx, bc, 4.5)
    ctx.save(); ctx.new_path(); ell(ctx, 0, -62, 92, 58); ctx.clip()
    ctx.new_path(); ell(ctx, 18, -22, 70, 22); ctx.set_source_rgba(*bl); ctx.fill(); ctx.restore()
    ctx.new_path(); ell(ctx, -48, -52, 50, 46); fs(ctx, dark, 4.5)
    ctx.new_path(); ctx.arc(-108, -78, 20, 0, 6.3); fs(ctx, (1, 1, 1, 1), 4.5)
    # front paw
    ctx.new_path(); ell(ctx, 62, -10, 30, 13); fs(ctx, bl, 4.5)
    # head
    ctx.new_path(); ell(ctx, 82, -98, 50, 43); fs(ctx, bc, 4.5)
    ctx.new_path(); ell(ctx, 108, -86, 24, 18); ctx.set_source_rgba(*bl); ctx.fill()
    # cheek + eye
    ctx.new_path(); ctx.arc(80, -80, 12, 0, 6.3); ctx.set_source_rgba(*hexc("#f2a7b0", 0.6)); ctx.fill()
    if eyes_closed:
        ctx.new_path(); ctx.arc(94, -108, 9, 0.2, math.pi - 0.2); ctx.set_line_width(4); ctx.set_source_rgba(*INK); ctx.stroke()
    else:
        ctx.new_path(); ctx.arc(95, -108, 10.5, 0, 6.3); fs(ctx, (1, 1, 1, 1), 3.5)
        ctx.new_path(); ctx.arc(97, -108, 6.3, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill()
        ctx.new_path(); ctx.arc(99, -111, 2.2, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    # nose + mouth (chew wiggle)
    ch = chew * math.sin(t * 16)
    ctx.new_path(); ell(ctx, 130, -96 + 2 * ch, 7, 5.5); ctx.set_source_rgba(*hexc("#e0788a")); ctx.fill()
    ctx.new_path(); ctx.move_to(130, -91); ctx.line_to(128, -82 + 5 * abs(ch)); ctx.move_to(128, -82 + 5 * abs(ch))
    ctx.curve_to(120, -76 + 6 * abs(ch), 112, -78, 108, -82); ctx.set_line_width(3.5); ctx.set_source_rgba(*INK); ctx.stroke()
    ctx.set_line_width(2.5)
    for dy in (-3, 5):
        ctx.new_path(); ctx.move_to(116, -90); ctx.line_to(150, -96 + dy); ctx.stroke()
    if alpha < 1: ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    ctx.restore()

def guinea(ctx, x, y, s, t, flip=False, droop=0.0, chew=0.0, rot=0.0, body="#d9a05b", belly="#f3e2c3", alpha=1.0, squash=1.0, eyes_closed=False):
    if alpha <= 0: return
    ctx.save()
    if alpha < 1: ctx.push_group()
    ctx.translate(x, y); ctx.rotate(rot); ctx.scale(-s if flip else s, s * squash)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    bc, bl = hexc(body), hexc(belly); dark = tuple(c * 0.8 for c in bc[:3]) + (1,); white = (1, 1, 1, 1)
    for fx in (-50, 40):
        ctx.new_path(); ell(ctx, fx, -8, 22, 12); fs(ctx, bl, 4.5)
    ctx.new_path(); ell(ctx, -5, -52, 104, 52); fs(ctx, bc, 4.5)
    ctx.save(); ctx.new_path(); ell(ctx, -5, -52, 104, 52); ctx.clip()
    ctx.new_path(); ell(ctx, -45, -62, 48, 38); ctx.set_source_rgba(*dark); ctx.fill()
    ctx.new_path(); ell(ctx, 20, -78, 40, 30); ctx.set_source_rgba(*white); ctx.fill()
    ctx.new_path(); ell(ctx, 15, -16, 80, 18); ctx.set_source_rgba(*bl); ctx.fill(); ctx.restore()
    ctx.new_path(); ell(ctx, 88, -62, 44, 40); fs(ctx, bc, 4.5)
    ctx.new_path(); ell(ctx, 104, -50, 24, 18); ctx.set_source_rgba(*white); ctx.fill()
    ear = lerp(0, 0.5, droop)
    ctx.save(); ctx.translate(66, -92); ctx.rotate(-0.4 + ear)
    ctx.new_path(); ell(ctx, 0, 0, 18, 14); fs(ctx, hexc("#e89aa6"), 4); ctx.restore()
    if eyes_closed:
        ctx.new_path(); ctx.arc(100, -72, 8, 0.2, math.pi - 0.2); ctx.set_line_width(4); ctx.set_source_rgba(*INK); ctx.stroke()
    else:
        ctx.new_path(); ctx.arc(101, -72, 9, 0, 6.3); fs(ctx, white, 3.5)
        ctx.new_path(); ctx.arc(103, -72, 5.5, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill()
        ctx.new_path(); ctx.arc(105, -75, 2, 0, 6.3); ctx.set_source_rgba(*white); ctx.fill()
    ch = chew * math.sin(t * 16)
    ctx.new_path(); ell(ctx, 128, -58 + 2 * ch, 7, 6); ctx.set_source_rgba(*hexc("#c86a78")); ctx.fill()
    ctx.new_path(); ctx.move_to(124, -52); ctx.curve_to(120, -42 + 5 * abs(ch), 110, -42, 104, -48); ctx.set_line_width(3.5); ctx.set_source_rgba(*INK); ctx.stroke()
    if alpha < 1: ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    ctx.restore()

_rabbit = rabbit
def rabbit(*a, **k):
    if CFG.get("animal") == "guinea":
        k.pop("body", None) if CFG.get("friend_only") else None
        return guinea(*a, **k)
    return _rabbit(*a, **k)

# ---------- props ----------
def cage(ctx, k, squeeze=0.0):
    if k <= 0.002: return
    x0, x1, y0 = 330, 750, 930
    ctx.save(); ctx.translate(540, FLOOR + 5); ctx.scale(k, k); ctx.translate(-540, -FLOOR - 5)
    ctx.new_path(); ctx.rectangle(x0, y0, x1 - x0, FLOOR + 5 - y0); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()
    ctx.new_path(); ctx.rectangle(x0, FLOOR - 22, x1 - x0, 27); fs(ctx, hexc("#4a5a8a"), 5)
    ctx.set_source_rgba(*hexc("#6f7480")); ctx.set_line_width(5)
    for x in range(x0 + 20, x1, 38):
        ctx.new_path(); ctx.move_to(x, y0); ctx.line_to(x, FLOOR - 22); ctx.stroke()
    ctx.new_path(); ctx.rectangle(x0, y0 - 14, x1 - x0, 22); fs(ctx, hexc("#4a5a8a"), 5)
    ctx.new_path(); ctx.arc(540, y0 - 14, 36, math.pi, 2 * math.pi); ctx.set_line_width(8); ctx.set_source_rgba(*hexc("#6f7480")); ctx.stroke()
    ctx.restore()

def carrot(ctx, x, y, r=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(r)
    ctx.new_path(); ctx.move_to(-34, -9); ctx.line_to(30, 0); ctx.line_to(-34, 9); ctx.close_path(); fs(ctx, hexc("#f28a1e"), 4)
    for a in (-0.5, 0, 0.5):
        ctx.new_path(); ctx.move_to(-34, 0); ctx.line_to(-56, 12 * a * 3); ctx.set_line_width(5); ctx.set_source_rgba(*hexc("#3fae4f")); ctx.stroke()
    ctx.restore()

def bowl_c(ctx, x, k, kind):
    if k <= 0.002: return
    ctx.save(); ctx.translate(x, FLOOR); ctx.scale(k, k)
    if kind == "carrots":
        for i, (dx, dy, r) in enumerate(((-30, -34, 0.5), (20, -38, -0.4), (-5, -28, 0.1), (45, -26, 0.3))): carrot(ctx, dx, dy, r)
    if kind == "muesli":
        random.seed(6)
        for _ in range(40):
            ctx.new_path(); ell(ctx, random.uniform(-40, 40), random.uniform(-36, -18), 7, 4.5); fs(ctx, hexc(random.choice(["#c98b3c", "#6b4a2a", "#e6c86a", "#e9715a"])), 2)
    if kind == "greens":
        if CFG.get("peppers"):
            ctx.new_path(); ctx.arc(-40, -34, 20, 0, 6.3); fs(ctx, hexc("#e8382f"), 4)
            ctx.new_path(); ctx.arc(-14, -30, 17, 0, 6.3); fs(ctx, hexc("#f5b81f"), 4)
        for i, dx in enumerate((6, 34)):
            ctx.new_path(); ell(ctx, dx, -40, 20, 30); fs(ctx, hexc(["#3fae4f", "#5ec06a", "#2f9e5a"][i]), 4)
    if kind == "pellets":
        random.seed(3)
        for _ in range(14):
            ctx.new_path(); ell(ctx, random.uniform(-30, 30), random.uniform(-32, -22), 6, 4); fs(ctx, hexc("#8a6a3a"), 2)
    if kind == "water":
        ctx.new_path(); ell(ctx, 0, -2, 62, 10); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
        ctx.new_path(); ctx.move_to(-66, -50); ctx.line_to(66, -50); ctx.curve_to(60, 0, 30, 4, 0, 4); ctx.curve_to(-30, 4, -60, 0, -66, -50); ctx.close_path(); fs(ctx, hexc("#4a8fd9"), 5)
        ctx.new_path(); ell(ctx, 0, -50, 62, 9); fs(ctx, hexc("#bfe6f5"), 4)
    else:
        ctx.new_path(); ctx.move_to(-52, -24); ctx.line_to(52, -24); ctx.line_to(42, 0); ctx.line_to(-42, 0); ctx.close_path(); fs(ctx, hexc("#d9d2c4"), 5)
    ctx.restore()

def hay(ctx, k):
    if k <= 0.002: return
    ctx.save(); ctx.translate(235, FLOOR); ctx.scale(k, k)
    random.seed(11)
    ctx.new_path(); ell(ctx, 0, -6, 110, 18); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
    for _ in range(70):
        a = random.uniform(-0.9, 0.9) - 1.57; L = random.uniform(40, 90) * (1 - abs(a + 1.57) * 0.3); x = random.uniform(-70, 70)
        ctx.new_path(); ctx.move_to(x, -8); ctx.line_to(x + L * math.cos(a), -8 + L * math.sin(a))
        ctx.set_line_width(5); ctx.set_source_rgba(*hexc(random.choice(["#e6c04a", "#d9ae34", "#f0d467"]))); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()

def hut(ctx, k):
    if k <= 0.002: return
    ctx.save(); ctx.translate(800, FLOOR); ctx.scale(k, k)
    ctx.new_path(); ctx.move_to(-110, 0); ctx.line_to(-110, -90); ctx.curve_to(-110, -190, 110, -190, 110, -90); ctx.line_to(110, 0); ctx.close_path(); fs(ctx, hexc("#b8854f"), 5)
    ctx.new_path(); ctx.move_to(-48, 0); ctx.line_to(-48, -70); ctx.curve_to(-48, -135, 48, -135, 48, -70); ctx.line_to(48, 0); ctx.close_path(); fs(ctx, hexc("#2a1b10"), 4)
    ctx.set_source_rgba(*hexc("#8e6a3d")); ctx.set_line_width(3)
    for yy in (-150, -120, -90, -60, -30):
        ctx.new_path(); ctx.move_to(-108, yy + 20); ctx.line_to(-70, yy + 20); ctx.move_to(70, yy + 20); ctx.line_to(108, yy + 20); ctx.stroke()
    ctx.restore()

def chewtoys(ctx, k, bite=0.0):
    if k <= 0.002: return
    ctx.save(); ctx.translate(560, FLOOR); ctx.scale(k, k)
    ctx.new_path(); ctx.rectangle(-60, -46, 56, 46); fs(ctx, hexc("#d6a867"), 4)
    ctx.new_path(); ctx.rectangle(-12, -80, 50, 80); fs(ctx, hexc("#c4915a"), 4)
    ctx.new_path(); ell(ctx, 30, -14, 54, 15); fs(ctx, hexc("#c9a06a"), 4)
    ctx.new_path(); ell(ctx, 86, -14, 14, 14); fs(ctx, hexc("#d6a867"), 4)
    ctx.restore()

def fence(ctx, k):
    if k <= 0.002: return
    ctx.save(); ctx.translate(540, FLOOR + 6); ctx.scale(k, k); ctx.translate(-540, -FLOOR - 6)
    ctx.new_path(); ctx.rectangle(TX0, TY0 - 10, TX1 - TX0, FLOOR + 10 - TY0 + 6); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill()
    ctx.new_path(); ctx.rectangle(TX0, FLOOR - 8, TX1 - TX0, 14); fs(ctx, hexc("#d7c08a"), 4)
    ctx.set_source_rgba(*hexc("#6f7480")); ctx.set_line_width(5)
    for x in range(TX0 + 15, TX1, 48):
        ctx.new_path(); ctx.move_to(x, TY0 + 110); ctx.line_to(x, FLOOR - 8); ctx.stroke()
    for yy in (TY0 + 110, TY0 + 330):
        ctx.new_path(); ctx.move_to(TX0, yy); ctx.line_to(TX1, yy); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()

def hearts(ctx, x, y, t, n=3):
    for i in range(n):
        u = ((t * 0.6) + i / n) % 1
        ctx.save(); ctx.translate(x + 40 * math.sin(u * 5 + i) + i * 28, y - 200 * u); ctx.scale(1 + 0.4 * u, 1 + 0.4 * u)
        ctx.new_path(); ctx.move_to(0, 10); ctx.curve_to(-26, -10, -14, -30, 0, -14); ctx.curve_to(14, -30, 26, -10, 0, 10)
        ctx.set_source_rgba(*hexc("#ef5a7a", 1 - u)); ctx.fill(); ctx.restore()

def stress(ctx, x, y, k):
    if k <= 0.01: return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for a in range(4):
        ctx.save(); ctx.rotate(a * math.pi / 2 + 0.785); ctx.new_path(); ctx.arc(24, 0, 13, math.pi * 0.5, math.pi * 1.5)
        ctx.set_line_width(12); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*hexc("#e8382f")); ctx.stroke(); ctx.restore()
    ctx.restore()

def sparkles(ctx, g, seed):
    random.seed(seed)
    for q in range(10):
        sx, sy = random.uniform(TX0 + 40, TX1 - 40), random.uniform(TY0 + 120, FLOOR - 40)
        r = random.uniform(9, 17); a = random.uniform(0.4, 0.9)
        ctx.new_path(); ctx.move_to(sx, sy - r); ctx.curve_to(sx, sy, sx, sy, sx + r, sy); ctx.curve_to(sx, sy, sx, sy, sx, sy + r)
        ctx.curve_to(sx, sy, sx, sy, sx - r, sy); ctx.curve_to(sx, sy, sx, sy, sx, sy - r); ctx.set_source_rgba(1, 1, 0.8, a); ctx.fill()

def hopx(t, x0, x1, period=1.3, h=70):
    """returns x, y_offset, moving flag along a back-and-forth hop path"""
    p = (t / period) % 2.0; leg = p if p < 1 else 2 - p
    ph = (t / (period / 3)) % 1.0
    x = lerp(x0, x1, ease(leg)); return x, -h * math.sin(ph * math.pi), p >= 1

# ---------- camera ----------
CAM = dict(cage=(540, 1000, 1.7), bored=(540, 1030, 2.1), carrots=(540, 1030, 1.9), pen=(540, 930, 1.25), hay=(380, 1000, 1.6),
           greens=(540, 1000, 1.45), water=(520, 1010, 1.55), hide=(700, 990, 1.55), chew=(560, 1010, 1.6),
           friend=(540, 990, 1.4), binky=(540, 900, 1.3), run=(540, 960, 1.25), end=(540, 930, 1.2))

def camera(i, lt):
    s = shots[i]; tgt = CAM[s["id"]]
    prev = CAM[shots[i - 1]["id"]] if i > 0 else tgt
    u = ease(lt / 0.6)
    cx, cy, z = (lerp(prev[j], tgt[j], u) for j in range(3))
    return cx, cy, z * (1 + 0.035 * clamp(lt / s["dur"]))

def hook(ctx, lt):
    a = ease(lt / 0.25) * (1 - ease((lt - 2.2) / 0.4))
    if a <= 0: return
    k = 0.9 + 0.1 * backout(lt / 0.3)
    ctx.save(); ctx.translate(W / 2, 330); ctx.scale(k, k); ctx.push_group()
    text(ctx, T("hook1", "Your rabbit"), 0, -50, 94, (1, 1, 1, 1), stroke=INK, sw=14, ink=False)
    text(ctx, "is NOT okay", 0, 55, 104, hexc("#ffd23f"), stroke=INK, sw=16, ink=False)
    text(ctx, T("hook3", "in a cage"), 0, 160, 94, (1, 1, 1, 1), stroke=INK, sw=14, ink=False)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()

# ---------- frame ----------
def frame(ctx, i, lt):
    s = shots[i]; sid = s["id"]; g = s["start"] + lt; idx = ORDER.index(sid)
    def past(n): return idx > ORDER.index(n)
    def at(n): return sid == n
    ctx.set_source_rgb(1, 1, 1); ctx.paint()
    cx, cy, z = camera(i, lt)
    ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    room(ctx, False)
    # ---------- cage phase
    if idx <= ORDER.index("pen"):
        ck = 1.0
        if at("pen"): ck = 1 - ease(lt / 0.45)
        cage(ctx, ck, 0)
        if ck > 0.01:
            ctx.save(); ctx.translate(540, FLOOR); ctx.scale(ck, ck); ctx.translate(-540, -FLOOR)
            ek = ease((lt - 0.8) / 1.5) if at("bored") else (1.0 if idx > ORDER.index("bored") else 0.0)
            # carrots
            bowl_c(ctx, 410, backout((lt - 0.2) / 0.4) if at("carrots") else (1 if past("carrots") else 0), CFG.get("bad_food", "carrots"))
            rabbit(ctx, 520, FLOOR - 5, 0.8, g, droop=0.55 + 0.45 * ek, squash=1 - 0.05 * ek, chew=1 if at("carrots") and lt > 0.5 else 0)
            if at("bored"):
                stress(ctx, 690, 1000, backout((lt - 0.8) / 0.3))
            ctx.restore()
        if at("bored"):
            label(ctx, "bored", 420, 860, "#8a8a95", lt - 1.2, size=62, rot=-0.05)
            label(ctx, "stressed", 650, 915, "#e8382f", lt - 1.9, size=60, rot=0.05)
        if at("carrots"):
            label(ctx, T("l_bad", "too much sugar"), 540, 860, "#e8382f", lt - 1.4, size=58)
            cross(ctx, 760, 960, lt - 2.2)
    # ---------- pen phase
    if idx >= ORDER.index("pen"):
        pk = 1.0 if idx > ORDER.index("pen") else backout((lt - 0.35) / 0.45)
        fence(ctx, pk)
        hay(ctx, backout((lt - 0.3) / 0.5) if at("hay") else (1 if past("hay") else 0))
        bowl_c(ctx, 700, backout((lt - 0.3) / 0.4) if at("greens") else (1 if past("greens") else 0), "greens")
        bowl_c(ctx, 800, backout((lt - 0.9) / 0.4) if at("greens") else (1 if past("greens") else 0), "pellets")
        bowl_c(ctx, 420, backout((lt - 0.3) / 0.45) if at("water") else (1 if past("water") else 0), "water")
        hut(ctx, backout((lt - 0.3) / 0.5) if at("hide") else (1 if past("hide") else 0))
        chewtoys(ctx, backout((lt - 0.3) / 0.5) if at("chew") else (1 if past("chew") else 0))
        # rabbit
        if at("pen"):
            if lt < 0.9: rabbit(ctx, 540, FLOOR - 5, 0.8, g, droop=0.9, alpha=1 - ease((lt - 0.2) / 0.5))
            x, dy, fl = hopx(lt - 0.9, 330, 800, 1.5, 55) if lt > 0.9 else (540, 0, False)
            if lt >= 0.9: rabbit(ctx, x, FLOOR - 5 + dy, 1.0, g, flip=fl, droop=lerp(0.9, 0.0, ease((lt - 0.9) / 0.8)))
        elif at("hay"):
            rabbit(ctx, 360, FLOOR - 5, 1.0, g, chew=1 if lt > 0.9 else 0, droop=0.0)
        elif at("greens"):
            rabbit(ctx, 560, FLOOR - 5, 1.0, g, chew=1 if lt > 1.2 else 0)
        elif at("water"):
            rabbit(ctx, 330, FLOOR - 5, 1.0, g, droop=0.1)
        elif at("hide"):
            x, dy, fl = hopx(lt, 450, 700, 1.6, 50)
            rabbit(ctx, x, FLOOR - 5 + dy, 0.95, g, flip=fl)
        elif at("chew"):
            rabbit(ctx, 460, FLOOR - 5, 1.0, g, chew=1 if lt > 1.0 else 0)
        elif at("friend"):
            fk = ease(lt / 0.9)
            rabbit(ctx, 440, FLOOR - 5, 1.0, g)
            fx = lerp(1100, 700, fk); rabbit(ctx, fx, FLOOR - 5 - (abs(math.sin(g * 6)) * 40 if fk < 1 else 0), 0.95, g, flip=True, body="#f2efe8", belly="#ffffff")
            if lt > 1.4: hearts(ctx, 570, 930, g)
        elif at("binky"):
            p = (lt * 0.9) % 1.0; jh = 190 * math.sin(math.pi * min(1, p * 1.6)) if p * 1.6 < 1 else 0
            tw = math.sin(math.pi * min(1, p * 1.6)) * 0.9 * (1 if int(lt * 0.9) % 2 == 0 else -1)
            bx = lerp(380, 720, ease((math.sin(lt * 0.9 * math.pi) + 1) / 2))
            rabbit(ctx, bx, FLOOR - 5 - jh, 1.0, g, rot=tw, flip=math.cos(lt * 0.9 * math.pi) < 0, droop=0.0)
        elif at("run"):
            x, dy, fl = hopx(lt * 1.7, 260, 840, 1.5, 70)
            rabbit(ctx, x, FLOOR - 5 + dy, 1.0, g, flip=fl, rot=-0.08 if not fl else 0.08)
        elif at("end"):
            x, dy, fl = hopx(g * 0.8, 330, 780, 1.6, 45)
            rabbit(ctx, x, FLOOR - 5 + dy, 1.0, g, flip=fl)
        # extras
        if at("binky"): sparkles(ctx, g, int(lt * 12))
        # front top rail for depth
        ctx.save(); ctx.translate(540, FLOOR + 6); ctx.scale(pk, pk); ctx.translate(-540, -FLOOR - 6)
        ctx.new_path(); ctx.rectangle(TX0 - 8, TY0 + 100, TX1 - TX0 + 16, 18); fs(ctx, hexc("#4a5a8a"), 5); ctx.restore()
        # annotations
        if at("pen"):
            arrow(ctx, TX0 + 10, TY0 - 40, TX1 - 10, TY0 - 40, "#ffd23f", ease((lt - 1.5) / 0.5))
            label(ctx, "2 meters+", 540, TY0 - 105, "#f0a500", lt - 1.8, size=62, rot=0)
        if at("hay"):
            label(ctx, T("l_hay", "hay first"), 330, 840, "#c98f10", lt - 1.0, size=62)
            checkmark(ctx, 500, 800, lt - 1.8)
        if at("greens"):
            label(ctx, T("l_greens", "leafy greens"), 600, 850, "#2f9e5a", lt - 1.0, size=56)
            label(ctx, T("l_pellets", "few pellets"), 720, 960, "#8a6a3a", lt - 2.0, size=48, rot=0.05)
        if at("water"):
            label(ctx, T("l_water", "heavy bowl"), 500, 880, "#2a86d1", lt - 0.9, size=58)
            checkmark(ctx, 620, 830, lt - 1.7)
        if at("hide"):
            label(ctx, T("l_hide", "safe spot"), 790, 780, "#c98f55", lt - 1.2, size=58)
        if at("chew"):
            label(ctx, T("l_chew", "chew toys"), 560, 880, "#c98f55", lt - 0.9, size=58)
        if at("friend"):
            label(ctx, T("l_friend", "a friend"), 580, 840, "#ef5a7a", lt - 0.9, size=62)
        if at("binky"):
            label(ctx, T("l_joy", "binky!"), 540, 700, "#e63946", lt - 0.8, size=70)
        if at("run"):
            label(ctx, T("l_run", "daily run time"), 540, 760, "#2f9e5a", lt - 0.5, size=56)
    ctx.restore()
    # ---- screen overlays
    if at("cage"): hook(ctx, lt)
    if at("binky"): tag(ctx, "weeks later", lt - 0.05)
    if at("end"):
        a1 = backout((lt - 0.2) / 0.35); a2 = backout((lt - 1.0) / 0.35)
        ctx.save(); ctx.translate(270, 360); ctx.scale(a1, a1)
        ctx.new_path(); ctx.rectangle(-80, -55, 160, 110); fs(ctx, hexc("#cfd6e6", 0.9), 7)
        ctx.set_source_rgba(*hexc("#6f7480")); ctx.set_line_width(4)
        for x in range(-65, 80, 26): ctx.new_path(); ctx.move_to(x, -55); ctx.line_to(x, 55); ctx.stroke()
        ctx.restore()
        ctx.save(); ctx.translate(270, 360); cross(ctx, 0, 0, lt - 0.3); ctx.restore()
        ctx.save(); ctx.translate(810, 360); ctx.scale(a2, a2)
        ctx.new_path(); ctx.rectangle(-120, -62, 240, 124); fs(ctx, hexc("#d7c08a", 0.9), 7)
        ctx.set_source_rgba(*hexc("#6f7480")); ctx.set_line_width(4)
        for x in range(-100, 120, 40): ctx.new_path(); ctx.move_to(x, -62); ctx.line_to(x, 62); ctx.stroke()
        ctx.restore()
        checkmark(ctx, 810, 360, lt - 1.1)
        label(ctx, "cage", 270, 470, "#e8382f", lt - 0.5, size=52, rot=0)
        label(ctx, "pen", 810, 470, "#2f9e5a", lt - 1.2, size=52, rot=0)
    if at("end") and CFG.get("cta"):
        a3 = backout((lt - 1.6) / 0.4)
        ctx.save(); ctx.translate(W / 2, 600); ctx.scale(max(a3, 0.001), max(a3, 0.001)); text(ctx, CFG["cta"], 0, 0, 56, hexc("#ffd23f"), stroke=INK, sw=10, ink=False); ctx.restore()
    caption(ctx, s, lt)

def render_shot(i, still=None):
    s = shots[i]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    if still is not None:
        frame(ctx, i, still); surf.write_to_png(os.path.join(D, f"still_{i:02d}_{s['id']}_{still:.1f}.png")); return
    n = round(s["dur"] * FPS); tmp = os.path.join(D, "scenes", f"{i:02d}_tmp.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for f in range(n):
        frame(ctx, i, f / FPS); surf.flush(); p.stdin.write(bytes(surf.get_data()))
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
