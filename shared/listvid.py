"""listvid: silent text-list short ("ins and outs"). usage: listvid.py <dir>  (dir/list.json) -> dir/<name>.mp4
list.json: {"title":[l1,l2], "pairs":[[out,in],...], "end":[l1,l2], "yshift":0, "color":"#ffd23a", "outlabel":"OUT", "inlabel":"IN", "pair_dur":1.7}"""
import sys, os, json, math, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hq import *
from scipy import signal
C = hexc
D = os.path.abspath(sys.argv[1]); NAME = os.path.basename(D)
S = json.load(open(os.path.join(D, "list.json")))
YS = S.get("yshift", 0); PD = S.get("pair_dur", 1.7); HD = 1.7; ED = 2.6
pairs = S["pairs"]; TOT = HD + PD * len(pairs) + ED
rng = np.random.default_rng(11)
CONF = [(rng.uniform(0, W), rng.uniform(-900, 0), rng.uniform(250, 700), rng.uniform(-2, 2), rng.choice(["#ffd23a", "#ff6a6a", "#4af08a", "#6ab0ff", "#ffffff"])) for _ in range(90)]
def bg(ctx, t):
    ctx.set_source(lingrad(0, 0, 0, H, [(0, C("#0b0b2a")), (0.6, C("#1d1040")), (1, C("#0a0a1e"))])); ctx.paint()
    ctx.set_line_width(2); ctx.set_source_rgba(1, 1, 1, 0.05)
    for k in range(-2, 16):
        y = ((k * 140 + t * 60) % 2100) - 100; ctx.move_to(0, y); ctx.line_to(W, y); ctx.stroke()
def confetti(ctx, t, t0=0.0, dur=2.3):
    lt = t - t0
    if lt < 0 or lt > dur: return
    for x, y0, v, rot, col in CONF:
        y = y0 + v * lt + 300 * lt * lt * 0.3 + 800 * min(lt, 0.5); yy = y; xx = x + 40 * math.sin(lt * 3 + x)
        if yy > H + 50: continue
        ctx.save(); ctx.translate(xx, yy); ctx.rotate(lt * rot * 4); ctx.rectangle(-9, -5, 18, 10); ctx.set_source_rgba(*C(col)); ctx.fill(); ctx.restore()
def card(ctx, y, kind, label, body, age):
    """kind 'out' red / 'in' green; pops with spring"""
    if age < 0: return
    k = 0.3 + 0.7 * spring(age / 0.4); a = clamp(age / 0.08)
    col = "#ff4f5e" if kind == "out" else "#2fcf6a"; dark = "#7a1020" if kind == "out" else "#0d6b35"
    ctx.save(); ctx.translate(W / 2, y + YS); ctx.scale(k * 1.08, k * 1.08)
    ctx.push_group()
    ctx.new_path(); rrect(ctx, -400, -120, 800, 240, 50); ctx.set_source_rgba(0, 0, 0, .35); ctx.save(); ctx.translate(0, 10); ctx.fill(); ctx.restore()
    ctx.new_path(); rrect(ctx, -400, -120, 800, 240, 50); ctx.set_source(lingrad(0, -120, 0, 120, [(0, C(col)), (1, C(dark))])); ctx.fill_preserve(); ctx.set_line_width(8); ctx.set_source_rgba(*INK); ctx.stroke()
    text(ctx, label, -300, -70, 44, (1, 1, 1, .95), stroke=(0, 0, 0, 0), sw=0, ink=False)
    ctx.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    lines = body.split("|"); sz = 74 if len(lines) == 1 else 60
    for i, ln in enumerate(lines):
        ctx.set_font_size(sz); fit = min(1.0, 640 / max(ctx.text_extents(ln)[4], 1))
        text(ctx, ln, 20, (8 if len(lines) == 1 else -12 + 62 * i), int(sz * fit), (1, 1, 1, 1), stroke=INK, sw=10, ink=False)
    if kind == "out":
        ctx.set_line_width(14); ctx.set_source_rgba(1, 1, 1, .95); ctx.move_to(330, -80); ctx.line_to(370, -40); ctx.move_to(370, -80); ctx.line_to(330, -40); ctx.stroke()
    else:
        ctx.set_line_width(14); ctx.set_source_rgba(1, 1, 1, .95); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.move_to(325, -62); ctx.line_to(345, -42); ctx.line_to(375, -82); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()
def frame(t):
    sf_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(sf_)
    bg(ctx, t); accent = S.get("color", "#ffd23a")
    if t < HD - 0.05:
        lt = t + 0.25  # already popped at frame 0
        k = 0.7 + 0.3 * spring(lt / 0.45); sh = (math.sin(t * 40) * 6 if t < 0.5 else 0)
        ctx.save(); ctx.translate(W / 2 + sh, 560 + YS); ctx.scale(k, k)
        text(ctx, S["title"][0], 0, 0, 290, C(accent), stroke=INK, sw=22, ink=False); ctx.restore()
        ctx.save(); ctx.translate(W / 2, 800 + YS); ctx.scale(k, k)
        text(ctx, S["title"][1], 0, 0, 96, (1, 1, 1, 1), stroke=INK, sw=16, ink=False); ctx.restore()
        ctx.save(); ctx.translate(W / 2, 930 + YS); text(ctx, S["title"][2] if len(S["title"]) > 2 else "", 0, 0, 58, C("#ff6a6a"), stroke=INK, sw=10, ink=False); ctx.restore()
    confetti(ctx, t, 0.0)
    for i, (o, n) in enumerate(pairs):
        t0 = HD + i * PD
        if t < t0 - 0.02 or t > t0 + PD + 0.05: continue
        a_out = t - t0; a_in = t - t0 - 0.78
        ctx.save(); ctx.push_group()
        if t > t0 + PD - 0.15: pass
        card(ctx, 560, "out", S.get("outlabel", "OUT"), o, a_out)
        card(ctx, 860, "in", S.get("inlabel", "IN"), n, a_in)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(1 - ease((t - (t0 + PD - 0.12)) / 0.12) if t > t0 + PD - 0.12 else 1.0); ctx.restore()
        text(ctx, f"{i + 1}/{len(pairs)}", 880, 330 + YS, 48, (1, 1, 1, .8), stroke=INK, sw=8, ink=False)
    te = HD + PD * len(pairs)
    if t >= te:
        lt = t - te; k = 0.6 + 0.4 * spring(lt / 0.4)
        ctx.save(); ctx.translate(W / 2, 640 + YS); ctx.scale(k, k); text(ctx, S["end"][0], 0, 0, 150, C(accent), stroke=INK, sw=18, ink=False); ctx.restore()
        ctx.save(); ctx.translate(W / 2, 850 + YS); ctx.scale(k, k); text(ctx, S["end"][1], 0, 0, 56, (1, 1, 1, 1), stroke=INK, sw=12, ink=False); ctx.restore()
        if len(S["end"]) > 2:
            text(ctx, S["end"][2], W / 2, 1010 + YS, 50, C("#4af08a"), stroke=INK, sw=10, ink=False)
    # top progress bar
    ctx.rectangle(60, 250, 960, 8); ctx.set_source_rgba(1, 1, 1, .15); ctx.fill(); ctx.rectangle(60, 250, 960 * t / TOT, 8); ctx.set_source_rgba(*C(accent)); ctx.fill()
    sf_.flush(); return np.frombuffer(sf_.get_data(), np.uint8).reshape(H, W, 4).copy()
# audio: no voice, light SFX only (user adds a trending sound in-app)
sr = 24000; n_ = int(TOT * sr); au = np.zeros(n_ + sr)
def put(t, x, g=1.0):
    i = int(t * sr); au[i:i + len(x)] += x[:len(au) - i] * g
def env(n, a, d): t = np.arange(n) / sr; return np.minimum(t / a, 1) * np.exp(-t / d)
def ding(f=988):
    n = int(0.6 * sr); t = np.arange(n) / sr; return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 1.5 * t)) * env(n, .004, .2) * .3
def thud():
    n = int(0.3 * sr); t = np.arange(n) / sr; return np.sin(2 * np.pi * (120 - 60 * t / .3) * t) * env(n, .002, .08) * .8
def whoosh():
    n = int(0.3 * sr); x = rng.standard_normal(n); b, a = signal.butter(2, [400 / (sr / 2), 3000 / (sr / 2)], "band"); return signal.lfilter(b, a, x) * np.sin(np.pi * np.arange(n) / n) * .25
put(0.0, thud(), 1.0); put(0.0, whoosh(), 1.0); put(0.12, ding(1318), .8)
for i in range(len(pairs)):
    t0 = HD + i * PD; put(t0, thud(), .6); put(t0, whoosh(), .6); put(t0 + .78, ding(988 + 60 * i), 1.0)
put(HD + PD * len(pairs), ding(1568), 1.0); put(HD + PD * len(pairs) + .1, ding(2093), .7)
sf.write(os.path.join(D, "audio.wav"), au / max(1e-6, np.abs(au).max()) * 0.8, sr)
out = os.path.join(D, NAME + ".mp4")
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", os.path.join(D, "audio.wav"), "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-shortest", out], stdin=subprocess.PIPE)
nf = int(TOT * 30)
for f in range(nf): p.stdin.write(frame(f / 30).tobytes())
p.stdin.close(); p.wait()
# contact sheet
sheet = os.path.join(D, "qa_sheet.jpg")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vf", "fps=2,scale=240:-1,tile=9x3", "-frames:v", "1", sheet])
print("built", out, round(TOT, 1), "s")
