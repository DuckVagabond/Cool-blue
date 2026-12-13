import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "shared")); sys.path.insert(0, HERE)
os.environ.setdefault("VIDEO_DIR", HERE)
import kit
from kit import *
from script import LABELS, BADGES
D = HERE; shots, TOTAL = load(D)
RED, GREEN, GOLD = C("#ff4f5e"), C("#2fcf6a"), C("#ffd23f")
SEC = dict(hook=0.1, short=0.05, reuse=0.2, share=0.1, long=0.8, manager=0.9, twofa=1.0, result=1.0, end=0.1)
def sec_at(i, lt):
    sid = shots[i]["id"]; pv = SEC[shots[i - 1]["id"]] if i > 0 else SEC[sid]; return lerp(pv, SEC[sid], ease(lt / 1.0))

def bg(ctx, good, g):
    top, bot = (C("#14183a"), C("#070a1c")) if not good else (C("#0f3a4a"), C("#06202a"))
    ctx.set_source(lingrad(0, 0, 0, H, [(0, top), (1, bot)])); ctx.paint()
    col = (0.3, 1, 0.5) if not good else (0.4, 0.9, 1)
    for q in range(16):
        x = 40 + q * 66; u = (g * 0.15 + q * 0.37) % 1; ctx.new_path(); ctx.rectangle(x, 300 + u * 1300, 6, 60); ctx.set_source_rgba(*col, 0.10 * (1 - u)); ctx.fill()

def card(ctx, cx, cy, w, h, k=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(max(k, .001), max(k, .001)); shadow(ctx, 0, h / 2 + 10, w * .55, 26, 0.4)
    ctx.new_path(); rrect(ctx, -w / 2, -h / 2, w, h, 28); fill_grad(ctx, lingrad(0, -h / 2, 0, h / 2, [(0, (1, 1, 1, 1)), (1, C("#d8deee"))]), 6)
    return ctx

def lock(ctx, x, y, s=1.0, col=None, open_=False):
    col = col or C("#4a5470"); ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(0, -16, 26, math.pi, 2 * math.pi if not open_ else 1.6 * math.pi); ctx.line_to(26, -16) if not open_ else None; ctx.set_line_width(12); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*col); ctx.stroke()
    ctx.new_path(); rrect(ctx, -38, -14, 76, 60, 12); fill_grad(ctx, col, 5); ctx.new_path(); ctx.arc(0, 14, 8, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill(); ctx.restore()

def hacker(ctx, x, y, s, g, mood=0, look=0):
    ctx.save(); ctx.translate(x, y + 8 * math.sin(g * 2)); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-110, 130); ctx.curve_to(-120, -20, -80, -110, 0, -110); ctx.curve_to(80, -110, 120, -20, 110, 130); ctx.close_path(); fill_grad(ctx, lingrad(0, -110, 0, 130, [(0, C("#3a3f5a")), (1, C("#14162a"))]), 7)
    ctx.new_path(); ctx.arc(0, 0, 70, 0, 6.3); ctx.set_source_rgba(*C("#050610")); ctx.fill()
    for ex in (-28, 28): ctx.new_path(); ctx.arc(ex, -10, 13, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill(); ctx.new_path(); ctx.arc(ex + look * 5, -10, 6, 0, 6.3); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()
    ctx.new_path()
    if mood == 0: ctx.arc(0, 18, 34, 0.15, math.pi - 0.15)
    else: ctx.arc(0, 52, 30, math.pi + 0.3, 2 * math.pi - 0.3)
    ctx.set_line_width(8); ctx.set_source_rgba(*(C("#50ff90") if mood == 0 else C("#ff6a7a"))); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke(); ctx.restore()

def pill(ctx, x, y, txt, col, k, size=40, w=420):
    k = max(spring(k), .001); ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.new_path(); rrect(ctx, -w / 2, -38, w, 76, 38); ctx.set_source_rgba(*col); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.stroke()
    text(ctx, txt, 0, 2, size, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()

def field(ctx, cx, cy, txt, shown, col=None, size=60):
    n = int(len(txt) * clamp(shown)); ctx.new_path(); rrect(ctx, cx - 290, cy - 55, 580, 110, 18); ctx.set_source_rgba(*C("#eef1fa")); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(*C("#9aa8c8")); ctx.stroke()
    text(ctx, txt[:n], cx, cy + 2, size, col or C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False)

def tile(ctx, x, y, col, sym, k, red=0.0):
    k = max(spring(k), .001); ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.new_path(); rrect(ctx, -75, -75, 150, 150, 26); fill_grad(ctx, mix(C(col), RED, red), 6)
    text(ctx, sym, 0, 4, 64, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
    if red > 0.5: ctx.new_path(); ctx.arc(56, -56, 26, 0, 6.3); fill_grad(ctx, RED, 4); text(ctx, "!", 56, -54, 36, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
    ctx.restore()

def shield(ctx, x, y, s, k, col="#2fcf6a"):
    k = max(spring(k), .001) * s; ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.new_path(); ctx.move_to(0, -120); ctx.curve_to(60, -100, 100, -100, 110, -90); ctx.curve_to(110, 20, 70, 90, 0, 130); ctx.curve_to(-70, 90, -110, 20, -110, -90); ctx.curve_to(-100, -100, -60, -100, 0, -120); fill_grad(ctx, lingrad(0, -120, 0, 130, [(0, C(col)), (1, mix(C(col), (0, 0, 0, 1), 0.35))]), 8)
    ctx.new_path(); ctx.move_to(-44, 0); ctx.line_to(-12, 34); ctx.line_to(48, -34); ctx.set_line_width(20); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke(); ctx.restore()

def frame(ctx, i, lt, fno=0):
    s = shots[i]; sid = s["id"]; g = s["start"] + lt; good = sid in ("long", "manager", "twofa", "result")
    bg(ctx, good, g)
    z = 1.0 + 0.05 * max(0, 1 - lt / 0.2) ** 2; ctx.save(); ctx.translate(W / 2, 950); ctx.scale(z, z); ctx.translate(-W / 2, -950)
    if sid in ("hook", "end"):
        card(ctx, 540, 1000, 700, 300); lock(ctx, 540, 900, 0.8); ctx.restore(); field(ctx, 540, 1040, "123456", (lt - 0.2) / 0.8)
        hacker(ctx, 830, 640, 0.9, g, 0, 0.0)
        if lt > 1.4: pill(ctx, 540, 1230, "cracked: 0.1 sec", RED, (lt - 1.4) / 0.4)
    elif sid == "short":
        card(ctx, 540, 1000, 700, 300); lock(ctx, 540, 900, 0.8); ctx.restore(); field(ctx, 540, 1040, "qwerty", (lt - 0.3) / 0.7)
        u = clamp((lt - 1.0) / 0.8); ctx.new_path(); rrect(ctx, 250, 1200, 580, 26, 13); ctx.set_source_rgba(1, 1, 1, 0.2); ctx.fill(); ctx.new_path(); rrect(ctx, 250, 1200, max(26, 580 * u), 26, 13); ctx.set_source_rgba(*RED); ctx.fill()
        hacker(ctx, 830, 640, 0.9, g, 0, 0.0)
        if lt > 1.8: pill(ctx, 540, 1300, "cracked: 0.2 sec", RED, (lt - 1.8) / 0.4)
    elif sid == "reuse":
        ctx.save(); ctx.translate(540, 920); ctx.new_path(); ctx.arc(0, 0, 70, 0, 6.3); fill_grad(ctx, GOLD, 6); ctx.new_path(); ctx.arc(0, 0, 22, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill(); ctx.restore()
        pos = ((300, 700, "#4a6cf0", "@"), (780, 700, "#e86a4a", "$"), (300, 1140, "#b04af0", "f"), (780, 1140, "#2fb6a0", "#"))
        for j, (x, y, c, sym) in enumerate(pos):
            ctx.new_path(); ctx.move_to(540, 920); ctx.line_to(x, y); ctx.set_line_width(7); ctx.set_source_rgba(*GOLD[:3], 0.7); ctx.set_dash([14, 10]); ctx.stroke(); ctx.set_dash([])
            tile(ctx, x, y, c, sym, (lt - 0.3 - 0.15 * j) / 0.4, clamp((lt - 1.3 - 0.35 * j) / 0.2))
    elif sid == "share":
        card(ctx, 540, 960, 620, 520); ctx.new_path(); rrect(ctx, -260, -230, 520, 70, 18); ctx.set_source_rgba(*C("#2a86d1")); ctx.fill(); text(ctx, "Chat", 0, -196, 34, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
        k = spring((lt - 0.4) / 0.4); ctx.save(); ctx.scale(max(k, .001), max(k, .001)); ctx.new_path(); rrect(ctx, -230, -90, 460, 130, 26); ctx.set_source_rgba(*C("#4a90e8")); ctx.fill(); text(ctx, "my password is", 0, -50, 34, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False); text(ctx, "blue123", 0, 8, 46, GOLD, stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
        ctx.restore()
        hacker(ctx, 880, 690, 0.8, g, 0, -1.0)
        if lt > 1.2:
            u = ease((lt - 1.2) / 0.6); ctx.new_path(); ctx.move_to(760, 760); ctx.line_to(lerp(760, 640, u), lerp(760, 940, u)); ctx.set_line_width(8); ctx.set_source_rgba(*RED); ctx.set_dash([12, 10]); ctx.stroke(); ctx.set_dash([])
            pill(ctx, 540, 1290, "stolen!", RED, (lt - 1.6) / 0.4, 46, 300)
    elif sid == "long":
        card(ctx, 540, 1000, 780, 300); lock(ctx, 540, 900, 0.8, C("#1fa85a")); ctx.restore()
        words = ["blue", "tiger", "pizza", "moon"]; cols = [C("#2a86d1"), C("#e8682f"), C("#e8382f"), C("#6a5acd")]
        ctx.new_path(); rrect(ctx, 150, 985, 780, 110, 18); ctx.set_source_rgba(*C("#eef1fa")); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(*C("#9aa8c8")); ctx.stroke()
        x = 200
        for j, wd in enumerate(words):
            if lt > 0.3 + 0.5 * j:
                k = spring((lt - 0.3 - 0.5 * j) / 0.3); ctx.save(); ctx.translate(x + 85, 1040); ctx.scale(max(k, .001), max(k, .001)); text(ctx, wd, 0, 0, 52, cols[j], stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
            x += 175
        if lt > 2.0: pill(ctx, 540, 1260, "crack time: 400 years", C("#1fa85a"), (lt - 2.0) / 0.4, 38, 560)
    elif sid == "manager":
        k = spring((lt - 0.2) / 0.5); ctx.save(); ctx.translate(540, 980); ctx.scale(max(k, .001), max(k, .001)); shadow(ctx, 0, 330, 360, 30, 0.4)
        ctx.new_path(); rrect(ctx, -300, -300, 600, 600, 40); fill_grad(ctx, lingrad(0, -300, 0, 300, [(0, C("#8a93ab")), (1, C("#4a5068"))]), 8)
        ctx.new_path(); ctx.arc(0, 0, 120, 0, 6.3); fill_grad(ctx, lingrad(0, -120, 0, 120, [(0, C("#b0b8cc")), (1, C("#6a7088"))]), 7)
        for a in range(8): ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(100 * math.cos(a * .785 + lt), 100 * math.sin(a * .785 + lt)); ctx.set_line_width(8); ctx.set_source_rgba(*INK); ctx.stroke()
        ctx.new_path(); ctx.arc(0, 0, 26, 0, 6.3); fill_grad(ctx, GOLD, 5); ctx.restore()
        pw = ("x7#Kq!9v", "m2$Rb8@z", "P4&tN1%w")
        for j, p_ in enumerate(pw):
            kk = spring((lt - 0.9 - 0.35 * j) / 0.4); ctx.save(); ctx.translate(540, 1370 + j * 0 + 0); ctx.restore()
            if kk > 0:
                ctx.save(); ctx.translate(540 + (j - 1) * 330, 1300); ctx.scale(max(kk, .001), max(kk, .001)); ctx.new_path(); rrect(ctx, -150, -34, 300, 68, 16); fill_grad(ctx, (1, 1, 1, 1), 5); text(ctx, p_, 0, 2, 32, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
    elif sid == "twofa":
        card(ctx, 380, 980, 560, 420); ctx.new_path(); rrect(ctx, -210, -150, 420, 70, 18); ctx.set_source_rgba(*C("#2a86d1")); ctx.fill(); text(ctx, "Sign in", 0, -116, 36, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
        for j in range(3): ctx.new_path(); rrect(ctx, -200 + j * 140, -30, 120, 24, 12); ctx.set_source_rgba(*C("#c0c8dc")); ctx.fill()
        ctx.restore()
        k = spring((lt - 0.5) / 0.5); ctx.save(); ctx.translate(780, lerp(1300, 1040, min(k, 1))); ctx.rotate(0.08); ctx.new_path(); rrect(ctx, -110, -200, 220, 400, 34); fill_grad(ctx, lingrad(0, -200, 0, 200, [(0, C("#3a3f55")), (1, C("#1a1c28"))]), 6)
        ctx.new_path(); rrect(ctx, -92, -170, 184, 340, 18); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill(); text(ctx, "CODE", 0, -120, 28, C("#5a5f78"), stroke=(0, 0, 0, 0), sw=0, ink=False); text(ctx, "481 920", 0, -30, 40, C("#2a86d1"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
        hacker(ctx, 540, 620, 0.55, g, 0 if lt < 1.6 else 1)
        if lt > 1.6: shield(ctx, 540, 1330, 0.6, (lt - 1.6) / 0.4)
    elif sid == "result":
        shield(ctx, 540, 980, 2.0, (lt - 0.1) / 0.6)
        u = ease((lt - 0.8) / 0.8); hacker(ctx, lerp(300, -260, u), lerp(700, 560, u) , 0.6, g, 1)
        kit.sparkles(ctx, g)
    ctx.restore()
    for (txt, x, y, col, tt, size, rot) in LABELS.get(sid, []): label2(ctx, txt, x, y, col, lt - tt, size, rot)
    if sid == "hook": bigtext(ctx, [("Is this safe?", 400, 110, (1, 1, 1, 1)), ("Hackers love it", 520, 74, C("#ffd23f"))], lt, 2.0)
    if sid != "result": hudbar(ctx, "SECURITY", sec_at(i, lt))
    kit.overlay(ctx, shots, i, lt, fno, TOTAL, BADGES, cap_y=1500)
if __name__ == "__main__": kit.main(D, shots, frame); print("total", round(TOTAL, 2))
