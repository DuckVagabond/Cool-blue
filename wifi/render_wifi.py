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
HX0, HX1, HY0, HY1, MID, GROUND = 90, 990, 620, 1260, 940, 1260
DEV = [(250, 800, "phone"), (830, 800, "laptop"), (250, 1150, "tablet"), (830, 1130, "tv")]
RED, ORANGE, GREEN = C("#ff4f5e"), C("#ff9f43"), C("#2fcf6a")
# router state per shot: (x, y, R, strengths[4], speed)
ST = dict(hook=(180, 1195, 160, (0.15, 0.1, 0.35, 0.2), 8), hide=(180, 1195, 170, (0.2, 0.12, 0.4, 0.25), 12), floor=(940, 1228, 230, (0.25, 0.3, 0.3, 0.55), 15),
          far=(180, 1195, 200, (0.2, 0.08, 0.5, 0.25), 6), place=(540, 985, 520, (0.8, 0.85, 0.8, 0.85), 180), band=(540, 985, 520, (0.85, 0.9, 0.85, 0.9), 240),
          restart=(540, 985, 540, (0.9, 0.92, 0.9, 0.92), 260), result=(540, 985, 580, (1.0, 1.0, 1.0, 1.0), 300), end=(180, 1195, 160, (0.15, 0.1, 0.35, 0.2), 8))

def bg(ctx, t):
    X0, Y0, X1, Y1 = -500, -400, 1580, 2400
    ctx.set_source(lingrad(0, 0, 0, 1260, [(0, C("#7cc8f5")), (1, C("#dff2fc"))])); ctx.rectangle(X0, Y0, X1 - X0, GROUND - Y0); ctx.fill()
    for (cx, cy, s) in ((200, 330, 1.0), (850, 250, 1.3), (640, 520, 0.8)):
        x = cx + 30 * math.sin(t * 0.15 + cx); 
        for dx, dy, r in ((-40, 10, 38), (0, -10, 50), (45, 8, 40), (85, 14, 30)):
            ctx.new_path(); ctx.arc(x + dx * s, cy + dy * s, r * s, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.92); ctx.fill()
    ctx.new_path(); ctx.rectangle(X0, GROUND, X1 - X0, Y1 - GROUND); ctx.set_source(lingrad(0, GROUND, 0, 1700, [(0, C("#6cc36a")), (1, C("#3f9a4a"))])); ctx.fill()

def house(ctx):
    shadow(ctx, 540, GROUND + 12, 520, 24, 0.3)
    ctx.new_path(); ctx.move_to(60, HY0); ctx.line_to(540, 440); ctx.line_to(1020, HY0); ctx.close_path(); fill_grad(ctx, lingrad(0, 440, 0, HY0, [(0, C("#e8685a")), (1, C("#b9433a"))]), 7)
    rooms = ((HX0, HY0, 450, 320, "#e8e0ff"), (540, HY0, 450, 320, "#dff0ff"), (HX0, MID, 450, 320, "#fff1d6"), (540, MID, 450, 320, "#ffeacc"))
    for (x, y, w, h, col) in rooms:
        ctx.new_path(); ctx.rectangle(x, y, w, h); ctx.set_source(lingrad(0, y, 0, y + h, [(0, C(col)), (1, mix(C(col), C("#000000"), 0.08))])); ctx.fill()
    # furniture
    ctx.new_path(); rrect(ctx, 130, 860, 190, 70, 14); fill_grad(ctx, C("#ff9fb8"), 4); ctx.new_path(); rrect(ctx, 130, 835, 70, 40, 12); fill_grad(ctx, C("#ffffff"), 4)   # bed
    ctx.new_path(); ctx.rectangle(720, 880, 220, 20); fill_grad(ctx, C("#8a6a4a"), 4); ctx.new_path(); ctx.rectangle(740, 900, 14, 40); ctx.rectangle(906, 900, 14, 40); ctx.set_source_rgba(*C("#6b4a2a")); ctx.fill()
    ctx.new_path(); rrect(ctx, 330, 1190, 170, 70, 18); fill_grad(ctx, C("#a99bff"), 4); ctx.new_path(); rrect(ctx, 330, 1150, 170, 50, 16); fill_grad(ctx, C("#8a7fe0"), 4)  # sofa
    ctx.new_path(); ctx.rectangle(700, 1200, 200, 16); fill_grad(ctx, C("#c9985a"), 4); ctx.new_path(); ctx.rectangle(710, 1216, 14, 44); ctx.rectangle(876, 1216, 14, 44); ctx.set_source_rgba(*C("#8a6a4a")); ctx.fill()
    # slabs + walls (they block signal)
    for (x, y, w, h) in ((HX0 - 10, MID - 10, 920, 22), (HX0 - 10, HY0 - 10, 920, 18), (HX0 - 10, GROUND - 8, 920, 20)):
        ctx.new_path(); ctx.rectangle(x, y, w, h); fill_grad(ctx, lingrad(0, y, 0, y + h, [(0, C("#d9b48a")), (1, C("#a9825a"))]), 5)
    for (x, y, w, h) in ((HX0 - 12, HY0, 22, 640), (HX1 - 10, HY0, 22, 640), (530, HY0, 22, 640)):
        ctx.new_path(); ctx.rectangle(x, y, w, h); fill_grad(ctx, lingrad(x, 0, x + w, 0, [(0, C("#d9b48a")), (1, C("#a9825a"))]), 5)
        ctx.set_source_rgba(0.3, 0.15, 0.05, 0.3); ctx.set_line_width(3)
        for yy in range(y + 30, y + h, 40): ctx.new_path(); ctx.move_to(x, yy); ctx.line_to(x + w, yy); ctx.stroke()

def bars(ctx, x, y, level, s=1.0):
    col = RED if level < 0.34 else (ORANGE if level < 0.62 else GREEN); n = int(level * 4 + 0.999) if level > 0.02 else 0
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); rrect(ctx, -48, -34, 96, 68, 14); ctx.set_source_rgba(1, 1, 1, 0.92); ctx.fill_preserve(); ctx.set_line_width(4); ctx.set_source_rgba(*INK); ctx.stroke()
    for b in range(4):
        h = 14 + 9 * b; ctx.new_path(); rrect(ctx, -30 + b * 16, 22 - h, 11, h, 3); ctx.set_source_rgba(*(col if b < n else C("#d0d4de"))); ctx.fill()
    ctx.restore()

def device(ctx, x, y, kind, level, t):
    ctx.save(); ctx.translate(x, y)
    if kind == "phone": ctx.new_path(); rrect(ctx, -22, -40, 44, 80, 8); fill_grad(ctx, lingrad(0, -40, 0, 40, [(0, C("#4a4f6a")), (1, C("#1a1c28"))]), 4); ctx.new_path(); rrect(ctx, -16, -33, 32, 66, 5); ctx.set_source_rgba(*C("#6a9cf0")); ctx.fill()
    elif kind == "laptop": ctx.new_path(); rrect(ctx, -44, -34, 88, 56, 6); fill_grad(ctx, C("#2a2d3a"), 4); ctx.new_path(); rrect(ctx, -36, -28, 72, 44, 3); ctx.set_source_rgba(*C("#6a9cf0")); ctx.fill(); ctx.new_path(); rrect(ctx, -56, 22, 112, 10, 5); fill_grad(ctx, C("#9aa0b0"), 3)
    elif kind == "tablet": ctx.new_path(); rrect(ctx, -34, -44, 68, 88, 8); fill_grad(ctx, C("#2a2d3a"), 4); ctx.new_path(); rrect(ctx, -28, -38, 56, 76, 4); ctx.set_source_rgba(*C("#7dd0a0")); ctx.fill()
    else: ctx.new_path(); rrect(ctx, -52, -34, 104, 62, 6); fill_grad(ctx, C("#2a2d3a"), 4); ctx.new_path(); rrect(ctx, -46, -28, 92, 50, 3); ctx.set_source_rgba(*C("#e8a0c0")); ctx.fill(); ctx.new_path(); ctx.rectangle(-8, 28, 16, 12); ctx.set_source_rgba(*INK); ctx.fill()
    if level < 0.3:
        u = (t * 1.2) % 1; ctx.new_path(); ctx.arc(0, 0, 14, u * 6.28, u * 6.28 + 4.4); ctx.set_line_width(5); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()
    bars(ctx, x, y - 90, level, 0.9)

def router(ctx, x, y, s, t, led=GREEN):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for ax in (-34, 34): ctx.new_path(); ctx.move_to(ax, -10); ctx.line_to(ax * 1.5, -78); ctx.set_line_width(12); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*C("#4a4f60")); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.new_path(); rrect(ctx, -70, -14, 140, 44, 10); fill_grad(ctx, lingrad(0, -14, 0, 30, [(0, C("#e8eaf2")), (1, C("#aab0c0"))]), 5)
    for k in range(3): ctx.new_path(); ctx.arc(-34 + k * 24, 8, 5, 0, 6.3); ctx.set_source_rgba(*(led if (int(t * 4) + k) % 3 != 0 else C("#3a3f50"))); ctx.fill()
    ctx.restore()

def rings(ctx, x, y, R, t, level):
    col = RED if level < 0.34 else (ORANGE if level < 0.62 else GREEN)
    ctx.save(); ctx.new_path(); ctx.rectangle(HX0, HY0, HX1 - HX0, GROUND - HY0); ctx.clip()
    for q in range(4):
        u = ((t * 0.45) + q / 4) % 1; ctx.new_path(); ctx.arc(x, y, max(4, u * R), math.pi, 2 * math.pi) if False else ctx.arc(x, y, max(4, u * R), 0, 6.3)
        ctx.set_line_width(10); ctx.set_source_rgba(*col[:3], 0.55 * (1 - u)); ctx.stroke()
    ctx.restore()

def cupboard(ctx, x, y, openk, t):
    ctx.save(); ctx.translate(x, y)
    ctx.new_path(); rrect(ctx, -60, -150, 120, 150, 8); fill_grad(ctx, lingrad(-60, 0, 60, 0, [(0, C("#a9703a")), (1, C("#7a4e28"))]), 6)
    ctx.new_path(); rrect(ctx, -48, -138, 96, 126, 4); ctx.set_source_rgba(*C("#3a2414")); ctx.fill()
    ctx.restore()
    router(ctx, x, y - 50, 0.55, t, GREEN)
    ctx.save(); ctx.translate(x, y)
    for sg in (-1, 1):
        w = 48 * (1 - 0.82 * openk); ctx.new_path(); rrect(ctx, 0 if sg > 0 else -w, -140, w, 128, 4) if sg > 0 else rrect(ctx, -48 if False else -w, -140, w, 128, 4)
        ctx.save(); ctx.translate(sg * 48 * (1 if sg > 0 else 1), 0); ctx.restore()
        fill_grad(ctx, lingrad(0, -140, 0, -12, [(0, C("#c18850")), (1, C("#8a5a30"))]), 4)
        ctx.new_path(); ctx.arc(sg * 8, -80, 5, 0, 6.3); ctx.set_source_rgba(*GOLD) if False else ctx.set_source_rgba(1, 0.85, 0.3, 1); ctx.fill()
    ctx.restore()

GOLD = C("#ffd23f")
def hud(ctx, mbps, level):
    col = RED if mbps < 40 else (ORANGE if mbps < 120 else GREEN)
    ctx.save(); ctx.translate(W / 2, 236)
    ctx.new_path(); rrect(ctx, -250, -50, 500, 100, 50); ctx.set_source_rgba(0.05, 0.1, 0.2, 0.75); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.stroke()
    for k in range(3): ctx.new_path(); ctx.arc(-170, 22, 18 + k * 14, -2.35, -0.8); ctx.set_line_width(7); ctx.set_source_rgba(*(col if k * 100 < mbps * 1.1 or k == 0 else C("#4a5470"))); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    text(ctx, "%d" % int(mbps), 20, -4, 64, col, stroke=(0, 0, 0, 0), sw=0, ink=False); text(ctx, "Mbps", 160, 6, 30, (1, 1, 1, 0.85), stroke=(0, 0, 0, 0), sw=0, ink=False)
    ctx.restore()

def sparkle(ctx, x, y, r, a):
    ctx.new_path(); ctx.move_to(x, y - r); ctx.curve_to(x, y, x, y, x + r, y); ctx.curve_to(x, y, x, y, x, y + r); ctx.curve_to(x, y, x, y, x - r, y); ctx.curve_to(x, y, x, y, x, y - r)
    ctx.set_source_rgba(1, 1, 0.7, a); ctx.fill()

def camera(i, lt, g):
    s = shots[i]; z = 1.12 + 0.06 * max(0, 1 - lt / 0.22) ** 2 + (0.03 * clamp(lt / s["dur"]) if s["id"] not in ("hook", "end") else 0)
    return 540 + 3 * math.sin(g * 0.9), 940 + 3 * math.cos(g * 0.7), z

def hook(ctx, lt):
    a = 1 - ease((lt - 2.7) / 0.4)
    if a <= 0: return
    ctx.save(); ctx.push_group()
    for j, (s, y, sz, col) in enumerate((("Slow Wi-Fi?", 430, 110, (1, 1, 1, 1)), ("It's not your provider", 560, 56, C("#ffd23f")))):
        k = 0.4 + 0.6 * spring((lt + 0.4 - 0.12 * j) / 0.45)
        ctx.save(); ctx.translate(W / 2, y); ctx.scale(k, k); text(ctx, s, 5, 9, sz, (0, 0, 0, .3), stroke=(0, 0, 0, .3), sw=18, ink=False); text(ctx, s, 0, 0, sz, col, stroke=INK, sw=15, ink=False); ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()

def frame(ctx, i, lt, fno=0):
    s = shots[i]; sid = s["id"]; g = s["start"] + lt; dur = s["dur"]
    ctx.set_source_rgb(0, 0, 0); ctx.paint()
    cx, cy, z = camera(i, lt, g)
    ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    bg(ctx, g); house(ctx)
    prev = ST[shots[i - 1]["id"]] if i > 0 else ST[sid]; cur = ST[sid]; u = ease(lt / 0.8)
    rx, ry = lerp(prev[0], cur[0], u), lerp(prev[1], cur[1], u); R = lerp(prev[2], cur[2], u)
    levels = [lerp(prev[3][k], cur[3][k], u) for k in range(4)]; speed = lerp(prev[4], cur[4], u)
    avg = sum(levels) / 4
    in_cup = sid in ("hook", "hide", "far", "end") or (sid == "floor" and False)
    if sid in ("hook", "end") and sid == "end" and lt < 2.0: in_cup = False
    rings(ctx, rx, ry - (50 if in_cup else 20), R, g, avg)
    for k, (dx, dy, kind) in enumerate(DEV): device(ctx, dx, dy, kind, levels[k], g)
    if sid in ("hook", "hide", "far") or (sid == "end" and lt > 1.2) or (sid == "place" and u < 0.9) or (sid == "floor" and u < 0.9):
        cupboard(ctx, 180, 1255, 1.0 if sid == "hide" and lt > 0.6 else 0.0, g)
    if sid == "end" and lt <= 1.2: pass
    if sid in ("floor",):
        if u >= 0.9: router(ctx, 940, 1252, 0.5, g, ORANGE)
    elif sid in ("place", "band", "restart", "result"):
        if sid == "place" and u < 0.9: pass
        else:
            ctx.new_path(); ctx.rectangle(480, 1010, 120, 12); fill_grad(ctx, C("#c9985a"), 4)
            router(ctx, 540, 1000, 0.7, g, GREEN)
    if sid == "restart":
        k = spring((lt - 0.3) / 0.5); ctx.save(); ctx.translate(540, 760); ctx.scale(max(k, .001), max(k, .001)); ctx.new_path(); ctx.arc(0, 0, 90, 0, 6.3); fill_grad(ctx, lingrad(0, -90, 0, 90, [(0, (1, 1, 1, 1)), (1, C("#dde3f0"))]), 6)
        ctx.new_path(); ctx.arc(0, 4, 42, -math.pi / 2 + 0.5, 3 * math.pi / 2 - 0.5); ctx.set_line_width(12); ctx.set_source_rgba(*C("#6a5acd")); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke(); ctx.new_path(); ctx.move_to(0, -52); ctx.line_to(0, -4); ctx.stroke()
        ctx.restore()
        if lt > 1.4: 
            k2 = spring((lt - 1.4) / 0.5); ctx.save(); ctx.translate(800, 760); ctx.scale(max(k2, .001), max(k2, .001)); ctx.new_path(); ctx.arc(0, 0, 70, 0, 6.3); fill_grad(ctx, C("#2fcf6a"), 6)
            ctx.new_path(); ctx.move_to(0, 34); ctx.line_to(0, -30); ctx.move_to(-26, -4); ctx.line_to(0, -32); ctx.line_to(26, -4); ctx.set_line_width(12); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke(); ctx.restore()
    if sid == "band":
        k = spring((lt - 0.3) / 0.5)
        for j, (nm, w, sp, col) in enumerate((("2.4 GHz", 0.45, "slower, longer range", "#ff9f43"), ("5 GHz", 0.95, "faster, shorter range", "#2fcf6a"))):
            ctx.save(); ctx.translate(540, 760 + j * 130); ctx.scale(max(k, .001), max(k, .001)); ctx.new_path(); rrect(ctx, -360, -52, 720, 104, 22); fill_grad(ctx, lingrad(0, -52, 0, 52, [(0, (1, 1, 1, 1)), (1, C("#dde3f0"))]), 5)
            text(ctx, nm, -240, -10, 34, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.new_path(); rrect(ctx, -110, -22, 440, 26, 13); ctx.set_source_rgba(*C("#d0d4de")); ctx.fill()
            ctx.new_path(); rrect(ctx, -110, -22, max(26, 440 * w * ease((lt - 0.8 - j * 0.5) / 0.7)), 26, 13); ctx.set_source_rgba(*C(col)); ctx.fill(); text(ctx, sp, 110, 28, 20, C("#5a5f78"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
    if sid == "far":
        ctx.new_path(); ctx.move_to(190, 1160); ctx.line_to(790, 780); ctx.set_line_width(8); ctx.set_source_rgba(*C("#e8382f")); ctx.set_dash([18, 14]); ctx.stroke(); ctx.set_dash([])
        for (wx, wy) in ((541, 840) if False else (541, 868), (430, 940)): 
            if lt > 1.3: cross(ctx, wx, wy, lt - 1.3 - (0 if wx > 500 else 0.5))
    if sid == "result":
        for q in range(12): sparkle(ctx, 140 + (q * 137) % 800, 640 + (q * 91) % 600, 9 + q % 3 * 4, 0.5 + 0.4 * math.sin(g * 3 + q))
    for (txt, x, y, col, tt, size, rot) in LABELS.get(sid, []): label2(ctx, txt, x, y, col, lt - tt, size, rot)
    if sid in ("hook", "end"):
        sp = (g * 1.2) % 1; ctx.save(); ctx.translate(540, 560); ctx.new_path(); ctx.arc(0, 0, 40, sp * 6.28, sp * 6.28 + 4.4); ctx.set_line_width(14); ctx.set_source_rgba(*INK); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke_preserve(); ctx.set_line_width(8); ctx.set_source_rgba(1, 1, 1, 1); ctx.stroke(); ctx.restore()
    ctx.restore()
    hud(ctx, speed, avg)
    if sid == "hook": hook(ctx, lt)
    vignette(ctx, 0.25); grain(ctx, fno)
    caption3(ctx, s, lt, y=1470)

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
