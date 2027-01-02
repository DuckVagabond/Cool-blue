"""povvid: first-person phone screen-recording simulation. usage: povvid.py <dir> (dir has lines.json, config.json, vo.json after tts)"""
import sys, os, json, math, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hq import *
from scipy import signal
import ez
C = hexc
D = os.path.abspath(sys.argv[1]); NAME = os.path.basename(D)
CFG = json.load(open(os.path.join(D, "config.json"))); YS = CFG.get("yshift", 0); CAPY = CFG.get("cap_y", 1330)
VO = json.load(open(os.path.join(D, "vo.json"))); PAD = 0.2
dur = [v["dur"] + PAD for v in VO]; start = np.concatenate([[0], np.cumsum(dur)])[:-1]; TOT = float(sum(dur))
INKC = (0.07, 0.07, 0.1, 1)
def rr(ctx, x, y, w, h, r): ctx.new_path(); rrect(ctx, x, y, w, h, r)
def fillrr(ctx, x, y, w, h, r, col, line=None):
    rr(ctx, x, y, w, h, r); ctx.set_source_rgba(*C(col)) if isinstance(col, str) else ctx.set_source_rgba(*col)
    if line: ctx.fill_preserve(); ctx.set_source_rgba(*C(line)); ctx.set_line_width(3); ctx.stroke()
    else: ctx.fill()
def T(ctx, s, x, y, size, col, weight=cairo.FONT_WEIGHT_BOLD, left=False, sw=0):
    ctx.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, weight); ctx.set_font_size(size)
    xb, yb, tw, th, xa, ya = ctx.text_extents(s)
    ctx.new_path(); ctx.move_to((x if left else x - tw / 2) - xb, y + th / 2); ctx.text_path(s)
    if sw: ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_width(sw); ctx.set_source_rgba(*INKC); ctx.stroke_preserve()
    ctx.set_source_rgba(*(C(col) if isinstance(col, str) else col)); ctx.fill()
def finger(ctx, x, y, press):
    ctx.save(); ctx.translate(x, y)
    ctx.new_path(); ctx.arc(0, 0, 54 - 10 * press, 0, 6.3); ctx.set_source_rgba(0.1, 0.1, 0.15, 0.22); ctx.fill()
    ctx.new_path(); ctx.arc(0, 0, 38 - 6 * press, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(0.1, 0.1, 0.15, 0.5); ctx.stroke(); ctx.restore()
def ripple(ctx, x, y, age):
    if age < 0 or age > 0.5: return
    ctx.new_path(); ctx.arc(x, y, 30 + 160 * age, 0, 6.3); ctx.set_line_width(8); ctx.set_source_rgba(0.04, 0.49, 1, 0.6 * (1 - age / 0.5)); ctx.stroke()
def fpos(pts, t):
    """pts [(t,x,y)] eased movement"""
    if t <= pts[0][0]: return pts[0][1], pts[0][2]
    for a, b in zip(pts, pts[1:]):
        if t <= b[0]:
            u = ease((t - a[0]) / max(b[0] - a[0], 1e-6)); return lerp(a[1], b[1], u), lerp(a[2], b[2], u)
    return pts[-1][1], pts[-1][2]
def statusbar(ctx, dark=False):
    col = "#ffffff" if dark else "#111118"
    T(ctx, "9:41", 120, 95, 40, col, left=True)
    fillrr(ctx, 880, 78, 70, 32, 9, col); fillrr(ctx, 953, 88, 6, 12, 3, col)
def tag(ctx):
    ty = CAPY - 150; fillrr(ctx, 330, ty, 420, 54, 27, (0, 0, 0, 0.6)); T(ctx, "DRAMATIZATION • FICTIONAL", 540, ty + 27, 26, "#ffffff")
# ---- scenes
def thread(ctx, lt, tapt):
    ctx.set_source(lingrad(0, 0, 0, H, [(0, C("#f7f7fb")), (1, C("#e9ebf3"))])); ctx.paint(); statusbar(ctx)
    fillrr(ctx, 0, 290, W, 130, 0, "#ffffff"); ctx.rectangle(0, 418, W, 2); ctx.set_source_rgba(0, 0, 0, 0.08); ctx.fill()
    T(ctx, "Toll Desk", 540, 345, 46, "#111118"); T(ctx, "Text Message", 540, 392, 28, "#8a8a95", weight=cairo.FONT_WEIGHT_NORMAL)
    T(ctx, "Today 9:41 AM", 540, 470, 30, "#8a8a95", weight=cairo.FONT_WEIGHT_NORMAL)
    a = clamp(lt / 0.12); k = 1.0
    fillrr(ctx, 80, 520, 820, 330, 50, "#e3e4ea")
    T(ctx, "Unpaid toll: $4.20.", 120, 590, 46, "#111118", left=True)
    T(ctx, "Pay today to avoid a late fee:", 120, 665, 42, "#111118", left=True, weight=cairo.FONT_WEIGHT_NORMAL)
    lc = "#0a5fd0" if (tapt is not None and lt > tapt) else "#0a7cff"
    T(ctx, "tollpay-secure.example/x", 120, 760, 42, lc, left=True)
    ctx.rectangle(120, 786, 640, 4); ctx.set_source_rgba(*C(lc)); ctx.fill()
def browser(ctx, lt, typed):
    ctx.set_source_rgba(1, 1, 1, 1); ctx.paint(); statusbar(ctx)
    fillrr(ctx, 70, 290, 940, 96, 48, "#eceef4"); T(ctx, "tollpay-secure.example", 540, 340, 38, "#111118")
    ctx.rectangle(70, 392, 940 * clamp(lt / 0.5), 6); ctx.set_source_rgba(*C("#0a7cff")); ctx.fill()
    T(ctx, "Toll Payment", 540, 520, 64, "#111118"); T(ctx, "Amount due", 540, 610, 34, "#6a6a75", weight=cairo.FONT_WEIGHT_NORMAL)
    T(ctx, "$4.20", 540, 710, 120, "#111118")
    fillrr(ctx, 110, 810, 860, 110, 24, "#f5f6fa", "#c9ccd8")
    s = "Card number" if typed <= 0 else ("• " * int(typed)).strip()
    T(ctx, s, 150, 865, 44 if typed <= 0 else 52, "#9a9ca8" if typed <= 0 else "#111118", left=True, weight=cairo.FONT_WEIGHT_NORMAL if typed <= 0 else cairo.FONT_WEIGHT_BOLD)
    fillrr(ctx, 110, 980, 860, 120, 60, "#0a7cff"); T(ctx, "Pay now", 540, 1040, 52, "#ffffff")
def codepage(ctx, lt, digits):
    ctx.set_source_rgba(1, 1, 1, 1); ctx.paint(); statusbar(ctx)
    fillrr(ctx, 70, 290, 940, 96, 48, "#eceef4"); T(ctx, "tollpay-secure.example", 540, 340, 38, "#111118")
    T(ctx, "Verify it's you", 540, 520, 64, "#111118"); T(ctx, "Enter the code we just sent", 540, 610, 36, "#6a6a75", weight=cairo.FONT_WEIGHT_NORMAL)
    code = "482193"
    for i in range(6):
        x = 100 + i * 150; fillrr(ctx, x, 720, 125, 160, 24, "#f5f6fa", "#0a7cff" if i == digits else "#c9ccd8")
        if i < digits: T(ctx, code[i], x + 62, 800, 80, "#111118")
    fillrr(ctx, 110, 980, 860, 120, 60, "#0a7cff"); T(ctx, "Confirm", 540, 1040, 52, "#ffffff")
def banner(ctx, lt):
    """dark notification sliding from top"""
    y = -200 + 200 * ease(lt / 0.3) if lt < 2.2 else -200 + 200 * (1 - ease((lt - 2.2) / 0.3))
    if lt > 2.6: return
    fillrr(ctx, 50, y + 270, 980, 200, 44, (0.12, 0.12, 0.15, 0.96)); fillrr(ctx, 90, y + 310, 64, 64, 16, "#34c759")
    T(ctx, "Messages  •  now", 180, y + 325, 28, "#b0b0bb", left=True, weight=cairo.FONT_WEIGHT_NORMAL)
    T(ctx, "Your code is 482193.", 180, y + 375, 40, "#ffffff", left=True); T(ctx, "Do not share it with anyone.", 180, y + 425, 34, "#d0d0da", left=True, weight=cairo.FONT_WEIGHT_NORMAL)
def processing(ctx, lt):
    ctx.set_source_rgba(1, 1, 1, 1); ctx.paint(); statusbar(ctx)
    for i in range(12):
        a = 0.12 + 0.88 * (((i - lt * 12) % 12) / 12.0); ctx.save(); ctx.translate(540, 700); ctx.rotate(i * math.pi / 6)
        ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(0.04, 0.49, 1, a); ctx.move_to(0, -70); ctx.line_to(0, -40); ctx.stroke(); ctx.restore()
    T(ctx, "Processing…", 540, 860, 52, "#111118")
def loss(ctx, lt):
    ctx.set_source(lingrad(0, 0, 0, H, [(0, C("#2a0810")), (1, C("#0a0a1e"))])); ctx.paint(); statusbar(ctx, True)
    k = 0.4 + 0.6 * spring(lt / 0.4); sh = math.sin(lt * 50) * 10 * max(0, 1 - lt / 0.6)
    ctx.save(); ctx.translate(540 + sh, 620); ctx.scale(k, k); T(ctx, "-$480", 0, 0, 300, "#ff3b4e", sw=22); ctx.restore()
    fillrr(ctx, 70, 820, 940, 240, 48, (1, 1, 1, 0.95)); fillrr(ctx, 110, 860, 64, 64, 16, "#ff3b4e")
    T(ctx, "CARD ALERT", 200, 885, 30, "#6a6a75", left=True, weight=cairo.FONT_WEIGHT_NORMAL)
    T(ctx, "$480.00 approved", 200, 945, 50, "#111118", left=True); T(ctx, "Online store • not you?", 200, 1010, 36, "#6a6a75", left=True, weight=cairo.FONT_WEIGHT_NORMAL)
def rule(ctx, lt, icon_name, l1, l2, col):
    ctx.set_source(lingrad(0, 0, 0, H, [(0, C("#0a1a30")), (1, C("#1a3a50"))])); ctx.paint(); statusbar(ctx, True)
    k = 0.6 + 0.4 * spring(lt / 0.4)
    ctx.save(); ctx.translate(540, 640); ctx.scale(k, k); ez.icon(ctx, icon_name, 0, 0, 250); ctx.restore()
    T(ctx, l1, 540, 900, 100, col, sw=16); T(ctx, l2, 540, 1030, 56, "#ffffff", sw=10)
def endq(ctx, lt, tapt):
    thread(ctx, lt, None)
    fillrr(ctx, 120, 930, 840, 150, 40, (0, 0, 0, 0.7)); T(ctx, "WOULD YOU HAVE TAPPED?", 540, 1005, 50, "#ffd23a")
def bg_frame(t):
    i = int(np.searchsorted(start, t, side="right") - 1); i = max(0, min(i, len(VO) - 1)); lt = t - start[i]
    sf_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(sf_)
    ctx.save(); ctx.translate(0, YS)
    L = dur[i]
    if i == 0:
        thread(ctx, lt, L - 0.22)
        pts = [(0.0, 820, 1180), (L - 0.3, 560, 790), (L, 560, 790)]
        fx, fy = fpos(pts, lt); pr = clamp((lt - (L - 0.24)) / 0.1) * (1 - clamp((lt - (L - 0.1)) / 0.1)); ripple(ctx, 560, 790, lt - (L - 0.22)); finger(ctx, fx, fy, pr)
    elif i == 1:
        typed = int(clamp((lt - 1.5) / 1.0) * 4) if lt > 1.5 else 0
        browser(ctx, lt, typed)
        fx, fy = fpos([(0, 560, 790), (1.0, 540, 865), (L, 540, 865)], lt); ripple(ctx, 540, 865, lt - 1.1); finger(ctx, fx, fy, clamp((lt - 1.1) / 0.1) * (1 - clamp((lt - 1.2) / 0.1)))
    elif i == 2:
        codepage(ctx, lt, min(6, int(max(0, lt - 1.6) / 0.16))); banner(ctx, lt)
    elif i == 3:
        digits = 6 if lt > 0.9 else min(6, int(lt / 0.15)); 
        if lt < 1.0: codepage(ctx, lt, digits); fx, fy = fpos([(0, 540, 900), (0.9, 540, 800)], lt); finger(ctx, fx, fy, 0)
        else: processing(ctx, lt)
    elif i == 4: loss(ctx, lt)
    elif i == 5: rule(ctx, lt, "cross", "DON'T TAP", "open the real site yourself", "#ff6a6a")
    elif i == 6: rule(ctx, lt, "lock", "NEVER SHARE", "a code. ever.", "#ffd23a")
    else: endq(ctx, lt, None); fx, fy = fpos([(0, 820, 1180), (L - 0.2, 560, 790)], lt); finger(ctx, fx, fy, 0)
    ctx.restore()
    if i <= 4: tag(ctx)
    caption3(ctx, {"words": VO[i]["words"]}, lt, y=CAPY, size=CFG.get("cap_size", 92))
    sf_.flush(); return np.frombuffer(sf_.get_data(), np.uint8).reshape(H, W, 4).copy()
# ---- audio
sr = 24000; au = np.zeros(int(TOT * sr) + sr); rng = np.random.default_rng(3)
def put(t, x, g=1.0):
    i = int(t * sr)
    if i < 0: return
    au[i:i + len(x)] += x[:len(au) - i] * g
def env(n, a, d): t = np.arange(n) / sr; return np.minimum(t / a, 1) * np.exp(-t / d)
def tap(): n = int(0.08 * sr); t = np.arange(n) / sr; return (np.sin(2 * np.pi * 1400 * t) * 0.5 + rng.standard_normal(n) * 0.15) * env(n, .001, .02)
def ding(): n = int(0.7 * sr); t = np.arange(n) / sr; return (np.sin(2 * np.pi * 1175 * t) + .6 * np.sin(2 * np.pi * 1760 * t)) * env(n, .003, .25) * .3
def buzz(): n = int(0.22 * sr); t = np.arange(n) / sr; return signal.sawtooth(2 * np.pi * 70 * t) * env(n, .005, .12) * .6
def thud(): n = int(0.35 * sr); t = np.arange(n) / sr; return np.sin(2 * np.pi * (110 - 50 * t / .35) * t) * env(n, .002, .1) * .9
def err(): n = int(0.5 * sr); t = np.arange(n) / sr; return (signal.square(2 * np.pi * 180 * t) * .3 + signal.square(2 * np.pi * 190 * t) * .3) * env(n, .005, .3)
def whoosh(): n = int(0.25 * sr); b, a = signal.butter(2, [400 / (sr / 2), 3000 / (sr / 2)], "band"); return signal.lfilter(b, a, rng.standard_normal(n)) * np.sin(np.pi * np.arange(n) / n) * .2
put(0.0, buzz(), 1.0); put(0.25, buzz(), 1.0); put(0.05, ding(), 0.7)
for i, v in enumerate(VO):
    x, _ = sf.read(os.path.join(D, f"vo_{i:02d}.wav")); put(start[i] + 0.04, x, 1.0)
    if i > 0: put(start[i], whoosh(), .7)
put(start[0] + dur[0] - 0.22, tap(), 1.0)
put(start[1] + 1.1, tap(), 1.0)
for k in range(4): put(start[1] + 1.5 + k * 0.25, tap(), .5)
put(start[2] + 0.05, ding(), 1.0)
for k in range(6): put(start[2] + 1.6 + k * 0.16, tap(), .5)
put(start[4], err(), 1.0); put(start[4], thud(), 1.0)
sf.write(os.path.join(D, "audio.wav"), au / max(1e-6, np.abs(au).max()) * 0.85, sr)
out = os.path.join(D, NAME + ".mp4")
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", os.path.join(D, "audio.wav"), "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-shortest", out], stdin=subprocess.PIPE)
for f in range(int(TOT * 30)): p.stdin.write(bg_frame(f / 30).tobytes())
p.stdin.close(); p.wait()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vf", "fps=2,scale=240:-1,tile=9x4", "-frames:v", "1", os.path.join(D, "qa_sheet.jpg")])
print("built", out, round(TOT, 1), "s")
