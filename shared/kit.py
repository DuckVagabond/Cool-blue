"""v3 video kit: shot timing, top progress bar, MISTAKE/FIX badge, final overlay, rendering entry point."""
import sys, os, json, subprocess
from hq import *
C = hexc
def load(D, pad=0.4, endpad=1.0):
    vo = json.load(open(os.path.join(D, "vo.json"))); shots = []; t0 = 0.0
    for i, v in enumerate(vo):
        d = v["dur"] + pad + (endpad if i == len(vo) - 1 else 0)
        shots.append(dict(id=v["id"], text=v["text"], vod=v["dur"], words=v.get("words"), start=t0, dur=d)); t0 += d
    json.dump([dict(id=s["id"], start=s["start"], dur=s["dur"]) for s in shots], open(os.path.join(D, "shots.json"), "w"))
    return shots, t0
def progress(ctx, g, total):
    ctx.new_path(); rrect(ctx, 60, 70, W - 120, 12, 6); ctx.set_source_rgba(1, 1, 1, 0.22); ctx.fill()
    ctx.new_path(); rrect(ctx, 60, 70, max(12, (W - 120) * clamp(g / total)), 12, 6); ctx.set_source_rgba(1, 0.85, 0.25, 1); ctx.fill()
def badge(ctx, txt, good, lt):
    k = spring((lt - 0.05) / 0.4)
    if k <= 0: return
    col = C("#22b45a") if good else C("#e8382f")
    ctx.save(); ctx.translate(W / 2, 150); ctx.scale(max(k, .001), max(k, .001))
    ctx.new_path(); rrect(ctx, -170, -34, 340, 68, 34); ctx.set_source_rgba(*col); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.stroke()
    text(ctx, txt, 0, 0, 38, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
def overlay(ctx, shots, i, lt, fno, total, badges, cap_y=1500, cap_size=72, top_dy=0):
    s = shots[i]; ctx.save(); ctx.translate(0, top_dy); progress(ctx, s["start"] + lt, total)
    if s["id"] in badges: badge(ctx, badges[s["id"]][0], badges[s["id"]][1], lt)
    ctx.restore()
    if s["id"] == "result": cta(ctx, lt)
    vignette(ctx, 0.25); grain(ctx, fno); caption3(ctx, s, lt, y=cap_y, size=cap_size)
def main(D, shots, frame):
    os.makedirs(os.path.join(D, "scenes"), exist_ok=True); order = [s["id"] for s in shots]
    def render_shot(i, still=None):
        s = shots[i]; surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
        if still is not None:
            frame(ctx, i, still, int(s["start"] * FPS)); surf.write_to_png(os.path.join(D, f"still_{i:02d}_{s['id']}_{still:.1f}.png")); return
        n = round(s["dur"] * FPS); tmp = os.path.join(D, "scenes", f"{i:02d}_tmp.mp4")
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "22", "-maxrate", "9M", "-bufsize", "18M", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        for f in range(n):
            frame(ctx, i, f / FPS, int(s["start"] * FPS) + f); surf.flush(); p.stdin.write(bytes(surf.get_data()))
        p.stdin.close()
        if p.wait() == 0: os.replace(tmp, os.path.join(D, "scenes", f"{i:02d}.mp4"))
    if sys.argv[1] == "still":
        for a in sys.argv[2:]:
            sid, t = a.split(":"); render_shot(order.index(sid), float(t))
    else:
        for a in sys.argv[2:]: render_shot(int(a))

# ---- v4 additions ----
def limb(ctx, pts, w, col):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for ww, c in ((w + 10, INK), (w, col)):
        ctx.new_path(); ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.set_line_width(ww); ctx.set_source_rgba(*c); ctx.stroke()
def bigtext(ctx, lines, lt, hold, alpha=1.0):
    a = (1 - ease((lt - hold) / 0.4)) * alpha
    if a <= 0: return
    ctx.save(); ctx.push_group()
    for j, (s, y, sz, col) in enumerate(lines):
        k = 0.4 + 0.6 * spring((lt + 0.4 - 0.12 * j) / 0.45)
        ctx.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(sz); k *= min(1.0, 940 / max(ctx.text_extents(s)[4], 1))
        ctx.save(); ctx.translate(W / 2, y); ctx.scale(k, k); text(ctx, s, 5, 9, sz, (0, 0, 0, .3), stroke=(0, 0, 0, .3), sw=18, ink=False); text(ctx, s, 0, 0, sz, col, stroke=INK, sw=15, ink=False); ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()
def hudbar(ctx, label, v, y=1610, invert=False):
    """pill meter at the bottom; v in 0..1; green when good"""
    good = (1 - v) if invert else v
    col = (1, 0.31, 0.37, 1) if good < 0.35 else ((1, 0.69, 0.18, 1) if good < 0.7 else (0.18, 0.81, 0.42, 1))
    ctx.save(); ctx.translate(W / 2, y)
    ctx.new_path(); rrect(ctx, -300, -40, 600, 80, 40); ctx.set_source_rgba(0.1, 0.1, 0.18, 0.8); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.stroke()
    text(ctx, label, -180, 2, 26, (1, 1, 1, 0.85), stroke=(0, 0, 0, 0), sw=0, ink=False)
    ctx.new_path(); rrect(ctx, -60, -14, 330, 28, 14); ctx.set_source_rgba(1, 1, 1, 0.2); ctx.fill()
    ctx.new_path(); rrect(ctx, -60, -14, max(28, 330 * clamp(v)), 28, 14); ctx.set_source_rgba(*col); ctx.fill(); ctx.restore()
def sparkles(ctx, g, n=12, y0=560, span=700):
    for q in range(n):
        x = 120 + (q * 137) % 860; y = y0 + (q * 91) % span; r = 8 + q % 3 * 4; a = 0.5 + 0.4 * math.sin(g * 3 + q)
        ctx.new_path(); ctx.arc(x, y, r, 0, 6.3); ctx.set_source_rgba(1, 1, 0.6, a); ctx.fill()
def cta(ctx, lt):
    k = spring((lt - 1.2) / 0.5)
    if k <= 0: return
    ctx.save(); ctx.translate(W / 2, 1610); ctx.scale(max(k, .001), max(k, .001))
    ctx.new_path(); rrect(ctx, -270, -36, 540, 72, 36); ctx.set_source_rgba(1, 0.85, 0.25, 1); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.stroke()
    text(ctx, "Follow for part 2", 0, 2, 38, INK, stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
