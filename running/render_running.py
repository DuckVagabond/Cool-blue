import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "shared")); sys.path.insert(0, HERE)
os.environ.setdefault("VIDEO_DIR", HERE)
import kit
from kit import *
from script import LABELS, BADGES
D = HERE; shots, TOTAL = load(D)
RED, GREEN, GOLD = C("#ff4f5e"), C("#2fcf6a"), C("#ffd23f")
GY = 1230
STAM = dict(hook=0.35, fast=0.1, daily=0.15, hold=0.1, slow=0.7, rest=0.85, breath=0.9, result=1.0, end=0.35)
def stam_at(i, lt):
    sid = shots[i]["id"]; pv = STAM[shots[i - 1]["id"]] if i > 0 else STAM[sid]; return lerp(pv, STAM[sid], ease(lt / 1.2))

def bg(ctx, good, g, speed):
    top, bot = (C("#ffb88a"), C("#ffe3b8")) if not good else (C("#7cc8f5"), C("#dff2fc"))
    ctx.set_source(lingrad(0, 0, 0, GY, [(0, top), (1, bot)])); ctx.paint()
    ctx.new_path(); ctx.arc(840, 560, 90, 0, 6.3); ctx.set_source_rgba(1, 0.97, 0.7, 1); ctx.fill()
    for layer, (col, base, sp) in enumerate((("#9ac8a0", 1010, 0.2), ("#6aaa7a", 1110, 0.5))):
        ctx.new_path(); ctx.move_to(0, GY)
        for x in range(0, W + 60, 40):
            ctx.line_to(x, base - 60 * math.sin((x + g * speed * 40 * sp) * 0.008 + layer) - 30 * math.sin((x + g * speed * 40 * sp) * 0.02))
        ctx.line_to(W, GY); ctx.close_path(); ctx.set_source_rgba(*C(col)); ctx.fill()
    ctx.new_path(); ctx.rectangle(0, GY, W, H - GY); ctx.set_source(lingrad(0, GY, 0, H, [(0, C("#d86a4a")), (1, C("#a8442c"))])); ctx.fill()
    for k in range(-1, 12):
        x = ((k * 140 - g * speed * 160) % 1500) - 200; ctx.new_path(); ctx.move_to(x, GY + 20); ctx.line_to(x + 90, GY + 20); ctx.set_line_width(8); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.stroke()

def runner(ctx, x, y, g, speed, amp, lean, mood, sweat=0, puff=False, rested=False):
    ph = g * speed * 6.283; bob = 8 * amp * abs(math.sin(ph)); hip = (x, y - bob)
    SHIRT, PANTS, SKIN = C("#e8682f"), C("#2a3a6a"), C("#f0c090")
    shadow(ctx, x, GY + 8, 150, 18, 0.3)
    legs = []
    for off in (math.pi, 0):
        th = 0.95 * amp * math.sin(ph + off); kn = (hip[0] + 150 * math.sin(th), hip[1] + 150 * math.cos(th))
        rel = -(0.35 + 1.05 * amp * (0.5 + 0.5 * math.sin(ph + off + 1.3))); a2 = th + rel
        ft = (kn[0] + 150 * math.sin(a2), kn[1] + 150 * math.cos(a2)); ft = (ft[0], min(ft[1], GY)); legs.append((kn, ft))
    for (kn, ft) in legs[:1]: limb(ctx, [hip, kn, ft], 44, mix(PANTS, (0, 0, 0, 1), 0.25)); limb(ctx, [ft, (ft[0] + 34, ft[1] + 4)], 26, C("#f4f4f4"))
    sh = (hip[0] + lean * 110, hip[1] - 170); 
    limb(ctx, [hip, sh], 90, SHIRT)
    for off, col in ((0, mix(SHIRT, (0, 0, 0, 1), 0.25)),):
        pass
    for off in (0, math.pi):
        sw = 1.1 * amp * math.sin(ph + off); el = (sh[0] + 85 * math.sin(sw + 0.4), sh[1] + 85 * math.cos(sw + 0.4)); hd = (el[0] + 85 * math.sin(sw + 1.6 + amp * 0.3), el[1] + 85 * math.cos(sw + 1.6 + amp * 0.3))
        if off == 0 or True: limb(ctx, [sh, el, hd], 30, SHIRT if off else mix(SHIRT, (0, 0, 0, 1), 0.2))
    for (kn, ft) in legs[1:]: limb(ctx, [hip, kn, ft], 48, PANTS); limb(ctx, [ft, (ft[0] + 34, ft[1] + 4)], 28, C("#ffffff"))
    hd = (sh[0] + lean * 40, sh[1] - 78); limb(ctx, [sh, (hd[0], hd[1] + 40)], 30, SKIN)
    ctx.save(); ctx.translate(*hd); ctx.new_path(); ctx.arc(0, 0, 62, 0, 6.3); fill_grad(ctx, lingrad(0, -62, 0, 62, [(0, C("#ffd5a8")), (1, C("#e8b080"))] if mood != 0 else [(0, C("#ffb0a0")), (1, C("#e88070"))]), 6)
    ctx.new_path(); ctx.arc(-6, -12, 64, math.pi * 0.95, math.pi * 2.1); ctx.close_path(); fill_grad(ctx, C("#4a3020"), 5)
    ctx.new_path(); ctx.arc(28, -6, 8, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill()
    ctx.new_path()
    if puff:
        ctx.arc(28, 28, 12, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill(); ctx.new_path(); ctx.arc(-10, 24, 34, 0, 6.3); ctx.set_source_rgba(1, 0.6, 0.55, 0.9); ctx.fill()
    elif mood == 0: ctx.arc(30, 40, 16, math.pi * 1.2, math.pi * 1.8); ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    elif mood == 1: ctx.move_to(14, 34); ctx.line_to(46, 34); ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    else: ctx.arc(30, 22, 20, 0.2, math.pi - 0.2); ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.new_path(); ctx.rectangle(-66, -34, 132, 18); ctx.set_source_rgba(*C("#2fcf6a")); ctx.fill()
    ctx.restore()
    for q in range(int(sweat * 5)):
        u = (g * 1.3 + q / 5) % 1; ctx.new_path(); ctx.arc(hd[0] - 40 - q * 14, hd[1] - 30 + u * 90, 7, 0, 6.3); ctx.set_source_rgba(0.5, 0.8, 1, 1 - u); ctx.fill()

def calendar(ctx, y, kinds, lt, t0=0.3):
    days = "MTWTFSS"
    for d in range(7):
        k = spring((lt - t0 - 0.12 * d) / 0.35); x = 130 + d * 137
        run = kinds[d]; col = C("#e8382f") if run == "x" else (C("#2fcf6a") if run == "r" else C("#2a86d1"))
        ctx.save(); ctx.translate(x, y); ctx.scale(max(k, .001), max(k, .001)); ctx.new_path(); rrect(ctx, -58, -80, 116, 160, 18); fill_grad(ctx, lingrad(0, -80, 0, 80, [(0, (1, 1, 1, 1)), (1, C("#dde3f0"))]), 5)
        ctx.new_path(); rrect(ctx, -58, -80, 116, 40, 18); ctx.set_source_rgba(*col); ctx.fill(); text(ctx, days[d], 0, -60, 28, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
        text(ctx, "RUN" if run in "xr" else "REST", 0, 20, 30, col, stroke=(0, 0, 0, 0), sw=0, ink=False)
        if run == "b": text(ctx, "zz", 0, 52, 28, C("#2a86d1"), stroke=(0, 0, 0, 0), sw=0, ink=False)
        ctx.restore()

def lungs(ctx, x, y, s, col, k=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * k, s * k)
    ctx.new_path(); ctx.move_to(0, -150); ctx.line_to(0, -40); ctx.set_line_width(26); ctx.set_source_rgba(*INK); ctx.stroke(); ctx.new_path(); ctx.move_to(0, -150); ctx.line_to(0, -40); ctx.set_line_width(14); ctx.set_source_rgba(*C("#f0a0b0")); ctx.stroke()
    for sg in (-1, 1):
        ctx.new_path(); ctx.move_to(sg * 14, -70); ctx.curve_to(sg * 140, -90, sg * 170, 40, sg * 120, 130); ctx.curve_to(sg * 60, 160, sg * 10, 100, sg * 14, -70); fill_grad(ctx, col, 7)
    ctx.restore()

def heart(ctx, x, y, bpm, g):
    k = 1 + 0.12 * math.sin(g * bpm / 60 * 6.283 * 0.5); ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.new_path(); ctx.move_to(0, 30); ctx.curve_to(-60, -10, -40, -60, 0, -28); ctx.curve_to(40, -60, 60, -10, 0, 30); fill_grad(ctx, C("#ff4f5e"), 6)
    ctx.restore(); text(ctx, "%d" % bpm, x, y + 70, 40, (1, 1, 1, 1), stroke=INK, sw=8, ink=False)

def frame(ctx, i, lt, fno=0):
    s = shots[i]; sid = s["id"]; g = s["start"] + lt; good = sid in ("slow", "rest", "breath", "result")
    SPEED = dict(hook=1.5, fast=2.6, daily=0.9, hold=1.8, slow=1.1, rest=0.0, breath=1.2, result=1.3, end=1.5)[sid]
    bg(ctx, good, g, SPEED)
    z = 1.0 + 0.05 * max(0, 1 - lt / 0.2) ** 2; ctx.save(); ctx.translate(W / 2, 950); ctx.scale(z, z); ctx.translate(-W / 2, -950)
    RX, RY = 500, 960
    if sid in ("hook", "end"):
        runner(ctx, RX, RY, g, 1.5 * (1 - 0.4 * clamp(lt / 3)), 0.8, 0.25, 0, sweat=1.0)
        heart(ctx, 860, 740, 150 + int(30 * clamp(lt / 3)), g)
        if lt > 1.5: kit_t = spring((lt - 1.5) / 0.4); ctx.save(); ctx.translate(250, 760); ctx.scale(max(kit_t, .001), max(kit_t, .001)); text(ctx, "huff huff", 0, 0, 54, (1, 1, 1, 1), stroke=INK, sw=11, ink=False); ctx.restore()
    elif sid == "fast":
        runner(ctx, RX, RY, g, 2.6, 1.0, 0.45, 0, sweat=1.0)
        for q in range(8): x = ((q * 190 - g * 1200) % 1300) - 100; ctx.new_path(); ctx.move_to(x, 640 + q * 55); ctx.line_to(x + 140, 640 + q * 55); ctx.set_line_width(7); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.stroke()
        heart(ctx, 860, 740, 190, g)
        k = spring((lt - 0.3) / 0.4); ctx.save(); ctx.translate(250, 760); ctx.scale(max(k, .001), max(k, .001)); ctx.new_path(); rrect(ctx, -140, -36, 280, 72, 36); ctx.set_source_rgba(*RED); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.stroke(); text(ctx, "sprint pace", 0, 2, 36, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
    elif sid == "daily":
        calendar(ctx, 560, "xxxxxxx", lt)
        runner(ctx, RX, RY + 20, g, 0.9, 0.35, 0.05, 0, sweat=0.6)
        for q in range(3): u = (g * 0.6 + q / 3) % 1; text(ctx, "zz", 760 + q * 30, 880 - u * 100, 40, (1, 1, 1, 1 - u), stroke=(0, 0, 0, 0), sw=0, ink=False)
    elif sid == "hold":
        runner(ctx, RX + 130, RY, g, 1.8, 0.8, 0.25, 0, puff=True)
        lungs(ctx, 250, 760, 1.0, C("#9aa0b0"))
        k = spring((lt - 1.0) / 0.4); ctx.save(); ctx.translate(250, 760); ctx.scale(max(k, .001), max(k, .001)); ctx.new_path(); ctx.arc(0, 0, 70, 0, 6.3); fill_grad(ctx, RED, 6); ctx.set_line_width(14); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path(); ctx.move_to(-26, -26); ctx.line_to(26, 26); ctx.move_to(26, -26); ctx.line_to(-26, 26); ctx.stroke(); ctx.restore()
    elif sid == "slow":
        runner(ctx, RX + 60, RY, g, 1.1, 0.45, 0.1, 2)
        ctx.save(); ctx.translate(330, 600 + 6 * math.sin(g * 3)); k = spring((lt - 0.5) / 0.4); ctx.scale(max(k, .001), max(k, .001)); ctx.new_path(); rrect(ctx, -170, -50, 340, 100, 30); fill_grad(ctx, (1, 1, 1, 1), 5); text(ctx, "Nice weather!", 0, 2, 40, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
        heart(ctx, 860, 740, 130, g)
    elif sid == "rest":
        calendar(ctx, 560, "rbrbrbr", lt)
        k = spring((lt - 1.4) / 0.5); ctx.save(); ctx.translate(540, 710); ctx.scale(max(k, .001), max(k, .001)); text(ctx, "muscles rebuild", 0, 0, 56, (1, 1, 1, 1), stroke=INK, sw=11, ink=False); ctx.restore()
        runner(ctx, RX, RY + 60, g, 0.0, 0.0, 0.0, 2)
    elif sid == "breath":
        ph = (lt * 0.5) % 1; cyc = (lt / 2.0) % 1; infl = 0.5 - 0.5 * math.cos(cyc * 6.283)
        lungs(ctx, 540, 860, 1.8, C("#ff9fb0"), 0.85 + 0.25 * infl)
        step = int((lt / 0.4) % 5); txt = ["IN 1", "IN 2", "IN 3", "OUT 1", "OUT 2"][step]
        text(ctx, txt, 540, 1210, 90, C("#2a86d1") if step < 3 else C("#e8682f"), stroke=INK, sw=14, ink=False)
        for q in range(5):
            ctx.new_path(); ctx.arc(300 + q * 120, 1330, 22, 0, 6.3); ctx.set_source_rgba(*(C("#2a86d1") if q < 3 else C("#e8682f"))); ctx.set_source_rgba(*((C("#2a86d1") if q < 3 else C("#e8682f"))[:3]), 1.0 if q == step else 0.3); ctx.fill()
    elif sid == "result":
        runner(ctx, RX, RY, g, 1.3, 0.55, 0.2, 2)
        ctx.save(); ctx.translate(840, 740); ctx.new_path(); ctx.arc(0, 0, 90, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*INK); ctx.stroke(); text(ctx, "30:00", 0, 2, 42, C("#1fa85a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
        kit.sparkles(ctx, g, 10, 560, 600)
    ctx.restore()
    for (txt, x, y, col, tt, size, rot) in LABELS.get(sid, []): label2(ctx, txt, x, y, col, lt - tt, size, rot)
    if sid == "hook": bigtext(ctx, [("Tired fast?", 400, 110, (1, 1, 1, 1)), ("You run it wrong", 520, 70, C("#ffd23f"))], lt, 1.5)
    if sid != "result": hudbar(ctx, "STAMINA", stam_at(i, lt))
    kit.overlay(ctx, shots, i, lt, fno, TOTAL, BADGES, cap_y=1500)
if __name__ == "__main__": kit.main(D, shots, frame); print("total", round(TOTAL, 2))
