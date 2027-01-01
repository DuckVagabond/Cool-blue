"""ez: declarative explainer engine. A video = spec.py (THEME, TITLE, HUD, MOODS, LABELS, SHOTS) + lines.json (9 shots).
Shot order: hook, m1, m2, m3, f1, f2, f3, res, end. Recurring duck mascot, icon library, primitives, auto badges/SFX."""
import sys, os, json, random
from hq import *
import kit
C = hexc
KINDS = ["hook", "m1", "m2", "m3", "f1", "f2", "f3", "res", "end"]
FEATURES = dict(trans=False, cover=False)
GOOD = {"f1", "f2", "f3", "res"}
RED, GREEN, GOLD = C("#ff4f5e"), C("#2fcf6a"), C("#ffd23f")

# ---------------------------------------------------------------- icons (unit space, radius ~1)
def _lw(ctx): return 0.075
def _fg(ctx, g): fill_grad(ctx, g, _lw(ctx))
def _vg(a, b, y0=-1, y1=1): return lingrad(0, y0, 0, y1, [(0, C(a)), (1, C(b))])
def ic_coin(ctx, col):
    ctx.new_path(); ctx.arc(0, 0, 1, 0, 6.3); _fg(ctx, _vg("#ffe680", "#e8a820")); ctx.new_path(); ctx.arc(0, 0, 0.68, 0, 6.3); ctx.set_source_rgba(*C("#c98a10")); ctx.set_line_width(0.07); ctx.stroke()
    text(ctx, "$", 0, 0.02, 1.0, C("#b97800"), stroke=(0, 0, 0, 0), sw=0, ink=False)
def ic_heart(ctx, col):
    ctx.new_path(); ctx.move_to(0, 0.9); ctx.curve_to(-1.3, -0.1, -0.8, -1.0, 0, -0.35); ctx.curve_to(0.8, -1.0, 1.3, -0.1, 0, 0.9); _fg(ctx, _vg("#ff7a8a", "#e8283f"))
def ic_star(ctx, col):
    ctx.new_path()
    for k in range(10):
        r = 1 if k % 2 == 0 else 0.45; a = -math.pi / 2 + k * math.pi / 5; (ctx.move_to if k == 0 else ctx.line_to)(r * math.cos(a), r * math.sin(a))
    ctx.close_path(); _fg(ctx, _vg("#ffe680", "#f0b020"))
def ic_bulb(ctx, col):
    ctx.new_path(); ctx.arc(0, -0.2, 0.7, 0, 6.3); _fg(ctx, _vg("#fff3a0", "#ffd23f")); ctx.new_path(); rrect(ctx, -0.35, 0.45, 0.7, 0.45, 0.1); _fg(ctx, C("#9aa2b4"))
def ic_clock(ctx, col):
    ctx.new_path(); ctx.arc(0, 0, 1, 0, 6.3); _fg(ctx, _vg("#ffffff", "#dfe5f2")); ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(0, -0.62); ctx.move_to(0, 0); ctx.line_to(0.42, 0.2); ctx.set_line_width(0.1); ctx.set_source_rgba(*INK); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
def ic_shield(ctx, col):
    ctx.new_path(); ctx.move_to(0, -1); ctx.curve_to(0.5, -0.85, 0.85, -0.85, 0.92, -0.75); ctx.curve_to(0.92, 0.2, 0.6, 0.75, 0, 1.05); ctx.curve_to(-0.6, 0.75, -0.92, 0.2, -0.92, -0.75); ctx.curve_to(-0.85, -0.85, -0.5, -0.85, 0, -1); _fg(ctx, _vg("#5cdc8a", "#1f9a52"))
    ctx.new_path(); ctx.move_to(-0.36, 0); ctx.line_to(-0.1, 0.28); ctx.line_to(0.4, -0.3); ctx.set_line_width(0.16); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
def ic_lock(ctx, col):
    ctx.new_path(); ctx.arc(0, -0.2, 0.5, math.pi, 2 * math.pi); ctx.line_to(0.5, 0.1); ctx.set_line_width(0.2); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(0.1); ctx.set_source_rgba(*C("#9aa2b4")); ctx.stroke()
    ctx.new_path(); rrect(ctx, -0.8, -0.1, 1.6, 1.1, 0.2); _fg(ctx, _vg("#ffd23f", "#e0a010")); ctx.new_path(); ctx.arc(0, 0.38, 0.14, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill()
def ic_drop(ctx, col):
    ctx.new_path(); ctx.move_to(0, -1); ctx.curve_to(0.9, 0.1, 0.8, 0.95, 0, 0.95); ctx.curve_to(-0.8, 0.95, -0.9, 0.1, 0, -1); _fg(ctx, _vg("#8fd8ff", "#2a86d1"))
def ic_fire(ctx, col):
    ctx.new_path(); ctx.move_to(0, -1); ctx.curve_to(0.9, -0.1, 1.0, 0.9, 0, 1); ctx.curve_to(-1.0, 0.9, -0.9, -0.1, -0.2, -0.5); ctx.curve_to(-0.2, -0.2, 0, -0.3, 0, -1); _fg(ctx, _vg("#ffd23f", "#ff5a2e"))
def ic_leaf(ctx, col):
    ctx.new_path(); ctx.move_to(-0.9, 0.9); ctx.curve_to(-1, -0.6, 0.2, -1.0, 0.95, -0.95); ctx.curve_to(1.0, 0, 0.3, 0.9, -0.9, 0.9); _fg(ctx, _vg("#7be08a", "#2a9a4a"))
def ic_sun(ctx, col):
    for k in range(8):
        a = k * math.pi / 4; ctx.new_path(); ctx.move_to(1.0 * math.cos(a), 1.0 * math.sin(a)); ctx.line_to(0.72 * math.cos(a), 0.72 * math.sin(a)); ctx.set_line_width(0.14); ctx.set_source_rgba(*C("#ffb02e")); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 0, 0.58, 0, 6.3); _fg(ctx, _vg("#fff3a0", "#ffc830"))
def ic_moon(ctx, col):
    ctx.new_path(); ctx.arc(0, 0, 0.95, 0.7, 2 * math.pi - 0.7); ctx.arc_negative(0.35, 0, 0.78, 2 * math.pi - 1.1, 1.1); ctx.close_path(); _fg(ctx, _vg("#fff3b0", "#e8c850"))
def ic_cloud(ctx, col):
    ctx.new_path(); ctx.arc(-0.5, 0.2, 0.45, math.pi / 2, 1.5 * math.pi); ctx.arc(-0.1, -0.2, 0.55, math.pi, 2 * math.pi); ctx.arc(0.5, 0.15, 0.5, 1.5 * math.pi, 2.5 * math.pi); ctx.close_path(); _fg(ctx, _vg("#ffffff", "#d4dcee"))
def ic_cup(ctx, col):
    ctx.new_path(); ctx.arc(0.65, 0.05, 0.38, -1.4, 1.4); ctx.set_line_width(0.2); ctx.set_source_rgba(*INK); ctx.stroke_preserve(); ctx.set_line_width(0.1); ctx.set_source_rgba(*C("#f4ead8")); ctx.stroke()
    ctx.new_path(); ctx.move_to(-0.75, -0.55); ctx.line_to(0.75, -0.55); ctx.line_to(0.6, 0.65); ctx.curve_to(0.5, 1.0, -0.5, 1.0, -0.6, 0.65); ctx.close_path(); _fg(ctx, _vg("#fffdf6", "#d8ceb8"))
    ctx.new_path(); ctx.rectangle(-0.7, -0.55, 1.4, 0.3); ctx.set_source_rgba(*C("#6a3a1a")); ctx.fill()
def ic_book(ctx, col):
    ctx.new_path(); rrect(ctx, -0.9, -0.7, 1.8, 1.4, 0.12); _fg(ctx, _vg("#6a8cf0", "#3a5cc0")); ctx.new_path(); ctx.move_to(0, -0.7); ctx.line_to(0, 0.7); ctx.set_line_width(0.07); ctx.set_source_rgba(*INK); ctx.stroke()
    for k in range(3): ctx.new_path(); ctx.move_to(0.2, -0.35 + k * 0.3); ctx.line_to(0.7, -0.35 + k * 0.3); ctx.set_line_width(0.06); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.stroke()
def ic_trophy(ctx, col):
    ctx.new_path(); ctx.move_to(-0.6, -0.8); ctx.line_to(0.6, -0.8); ctx.curve_to(0.6, 0.2, 0.3, 0.5, 0, 0.5); ctx.curve_to(-0.3, 0.5, -0.6, 0.2, -0.6, -0.8); _fg(ctx, _vg("#ffe680", "#e8a820")); ctx.new_path(); rrect(ctx, -0.12, 0.45, 0.24, 0.3, 0.05); _fg(ctx, C("#e8a820")); ctx.new_path(); rrect(ctx, -0.5, 0.72, 1.0, 0.22, 0.08); _fg(ctx, C("#6a4a20"))
def ic_dumbbell(ctx, col):
    ctx.new_path(); rrect(ctx, -0.6, -0.1, 1.2, 0.2, 0.05); _fg(ctx, C("#9aa2b4"))
    for sx in (-1, 1): ctx.new_path(); rrect(ctx, sx * 0.75 - 0.18, -0.55, 0.36, 1.1, 0.1); _fg(ctx, C("#4a4f60"))
def ic_apple(ctx, col):
    ctx.new_path(); ctx.move_to(0, -0.5); ctx.curve_to(0.6, -0.9, 1.1, -0.2, 0.8, 0.5); ctx.curve_to(0.6, 1.0, 0.2, 0.95, 0, 0.85); ctx.curve_to(-0.2, 0.95, -0.6, 1.0, -0.8, 0.5); ctx.curve_to(-1.1, -0.2, -0.6, -0.9, 0, -0.5); _fg(ctx, _vg("#ff7a6a", "#d8302a"))
    ctx.new_path(); ctx.move_to(0, -0.5); ctx.line_to(0.1, -0.95); ctx.set_line_width(0.1); ctx.set_source_rgba(*C("#6a4a20")); ctx.stroke()
def ic_car(ctx, col):
    ctx.new_path(); rrect(ctx, -1.0, -0.1, 2.0, 0.6, 0.2); _fg(ctx, _vg("#ff7a6a", "#d8302a")); ctx.new_path(); ctx.move_to(-0.55, -0.1); ctx.line_to(-0.3, -0.6); ctx.line_to(0.4, -0.6); ctx.line_to(0.7, -0.1); ctx.close_path(); _fg(ctx, _vg("#9ad0f0", "#5a9ad0"))
    for wx in (-0.6, 0.6): ctx.new_path(); ctx.arc(wx, 0.5, 0.26, 0, 6.3); _fg(ctx, C("#2a2d3a"))
def ic_eye(ctx, col):
    ctx.new_path(); ctx.move_to(-1, 0); ctx.curve_to(-0.4, -0.8, 0.4, -0.8, 1, 0); ctx.curve_to(0.4, 0.8, -0.4, 0.8, -1, 0); _fg(ctx, (1, 1, 1, 1)); ctx.new_path(); ctx.arc(0, 0, 0.36, 0, 6.3); _fg(ctx, C("#3a7ad0")); ctx.new_path(); ctx.arc(0, 0, 0.16, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill()
def ic_mail(ctx, col):
    ctx.new_path(); rrect(ctx, -1, -0.65, 2, 1.3, 0.14); _fg(ctx, _vg("#ffffff", "#dfe5f2")); ctx.new_path(); ctx.move_to(-1, -0.6); ctx.line_to(0, 0.1); ctx.line_to(1, -0.6); ctx.set_line_width(0.075); ctx.set_source_rgba(*INK); ctx.stroke()
def ic_phone(ctx, col):
    ctx.new_path(); rrect(ctx, -0.5, -0.95, 1.0, 1.9, 0.18); _fg(ctx, _vg("#4a4f6a", "#1a1c28")); ctx.new_path(); rrect(ctx, -0.4, -0.8, 0.8, 1.55, 0.08); ctx.set_source(_vg("#8abcff", "#5a8ae0")); ctx.fill()
def ic_bag(ctx, col):
    ctx.new_path(); ctx.arc(0, -0.3, 0.4, math.pi, 2 * math.pi); ctx.set_line_width(0.14); ctx.set_source_rgba(*INK); ctx.stroke(); ctx.new_path(); ctx.move_to(-0.8, -0.3); ctx.line_to(0.8, -0.3); ctx.line_to(0.95, 0.9); ctx.line_to(-0.95, 0.9); ctx.close_path(); _fg(ctx, _vg("#ff9fc0", "#e8508a"))
def ic_wash(ctx, col):
    ctx.new_path(); rrect(ctx, -0.9, -0.95, 1.8, 1.9, 0.18); _fg(ctx, _vg("#ffffff", "#d0d8ea")); ctx.new_path(); ctx.arc(0, 0.15, 0.6, 0, 6.3); _fg(ctx, _vg("#9ad0f0", "#3a86d0")); ctx.new_path(); ctx.arc(-0.55, -0.68, 0.09, 0, 6.3); ctx.set_source_rgba(*C("#e8382f")); ctx.fill()
def ic_thermo(ctx, col):
    ctx.new_path(); rrect(ctx, -0.18, -1, 0.36, 1.5, 0.18); _fg(ctx, (1, 1, 1, 1)); ctx.new_path(); ctx.arc(0, 0.62, 0.4, 0, 6.3); _fg(ctx, C("#e8382f")); ctx.new_path(); ctx.move_to(0, 0.6); ctx.line_to(0, -0.3); ctx.set_line_width(0.14); ctx.set_source_rgba(*C("#e8382f")); ctx.stroke()
def ic_check(ctx, col):
    ctx.new_path(); ctx.arc(0, 0, 1, 0, 6.3); _fg(ctx, _vg("#5cdc8a", "#1f9a52")); ctx.new_path(); ctx.move_to(-0.42, 0.02); ctx.line_to(-0.1, 0.34); ctx.line_to(0.48, -0.32); ctx.set_line_width(0.2); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
def ic_cross(ctx, col):
    ctx.new_path(); ctx.arc(0, 0, 1, 0, 6.3); _fg(ctx, _vg("#ff7a8a", "#d8283f")); ctx.new_path(); ctx.move_to(-0.38, -0.38); ctx.line_to(0.38, 0.38); ctx.move_to(0.38, -0.38); ctx.line_to(-0.38, 0.38); ctx.set_line_width(0.2); ctx.set_source_rgba(1, 1, 1, 1); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
def ic_skull(ctx, col):
    ctx.new_path(); ctx.arc(0, -0.1, 0.8, 0, 6.3); _fg(ctx, (0.95, 0.95, 0.95, 1)); ctx.new_path(); rrect(ctx, -0.35, 0.5, 0.7, 0.45, 0.1); _fg(ctx, (0.95, 0.95, 0.95, 1))
    for ex in (-0.3, 0.3): ctx.new_path(); ctx.arc(ex, -0.15, 0.2, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill()
def ic_zzz(ctx, col):
    text(ctx, "Z", -0.3, 0.3, 1.0, C("#7a9aff"), stroke=INK, sw=0.15, ink=False); text(ctx, "z", 0.35, -0.3, 0.7, C("#9ab0ff"), stroke=INK, sw=0.12, ink=False)
def ic_wifi(ctx, col):
    for r in (0.95, 0.65, 0.35): ctx.new_path(); ctx.arc(0, 0.7, r, -2.35, -0.8); ctx.set_line_width(0.16); ctx.set_source_rgba(*C("#2a86d1")); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 0.7, 0.1, 0, 6.3); ctx.set_source_rgba(*C("#2a86d1")); ctx.fill()
def ic_box(ctx, col):
    ctx.new_path(); rrect(ctx, -0.9, -0.7, 1.8, 1.5, 0.1); _fg(ctx, _vg("#d8a868", "#a87838")); ctx.new_path(); ctx.rectangle(-0.18, -0.7, 0.36, 1.5); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
def ic_chat(ctx, col):
    ctx.new_path(); rrect(ctx, -1, -0.7, 2, 1.1, 0.35); _fg(ctx, _vg("#ffffff", "#dfe5f2")); ctx.new_path(); ctx.move_to(-0.3, 0.35); ctx.line_to(-0.55, 0.9); ctx.line_to(0.1, 0.4); ctx.close_path(); _fg(ctx, (1, 1, 1, 1))
    for k in range(3): ctx.new_path(); ctx.arc(-0.45 + k * 0.45, -0.15, 0.11, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill()
def ic_mic(ctx, col):
    ctx.new_path(); rrect(ctx, -0.3, -0.95, 0.6, 1.2, 0.3); _fg(ctx, _vg("#c0c6d8", "#6a7088")); ctx.new_path(); ctx.arc(0, 0.1, 0.6, 0.1, math.pi - 0.1); ctx.set_line_width(0.11); ctx.set_source_rgba(*INK); ctx.stroke(); ctx.new_path(); ctx.move_to(0, 0.7); ctx.line_to(0, 1.0); ctx.stroke()
def ic_cart(ctx, col):
    ctx.new_path(); ctx.move_to(-1, -0.7); ctx.line_to(-0.7, -0.7); ctx.line_to(-0.4, 0.4); ctx.line_to(0.7, 0.4); ctx.line_to(0.9, -0.4); ctx.line_to(-0.65, -0.4); ctx.set_line_width(0.12); ctx.set_source_rgba(*INK); ctx.stroke()
    for wx in (-0.25, 0.55): ctx.new_path(); ctx.arc(wx, 0.75, 0.15, 0, 6.3); _fg(ctx, C("#6a7088"))
def ic_tire(ctx, col):
    ctx.new_path(); ctx.arc(0, 0, 1, 0, 6.3); _fg(ctx, C("#2a2d3a")); ctx.new_path(); ctx.arc(0, 0, 0.45, 0, 6.3); _fg(ctx, _vg("#d0d6e6", "#8a92aa"))
def ic_tshirt(ctx, col):
    ctx.new_path(); ctx.move_to(-0.4, -0.8); ctx.line_to(-1, -0.4); ctx.line_to(-0.7, 0.05); ctx.line_to(-0.55, -0.1); ctx.line_to(-0.55, 0.9); ctx.line_to(0.55, 0.9); ctx.line_to(0.55, -0.1); ctx.line_to(0.7, 0.05); ctx.line_to(1, -0.4); ctx.line_to(0.4, -0.8); ctx.curve_to(0.2, -0.55, -0.2, -0.55, -0.4, -0.8); _fg(ctx, _vg("#7ab0ff", "#3a70d8"))
def ic_egg(ctx, col):
    ctx.new_path(); ctx.move_to(0, -1); ctx.curve_to(0.8, -0.8, 0.9, 0.9, 0, 0.95); ctx.curve_to(-0.9, 0.9, -0.8, -0.8, 0, -1); _fg(ctx, _vg("#ffffff", "#ecdcc0"))
def ic_slide(ctx, col):
    ctx.new_path(); rrect(ctx, -1, -0.7, 2, 1.4, 0.1); _fg(ctx, (1, 1, 1, 1)); ctx.new_path(); rrect(ctx, -0.8, -0.5, 1.0, 0.16, 0.05); ctx.set_source_rgba(*C("#2a2d3a")); ctx.fill()
    for k in range(3): ctx.new_path(); rrect(ctx, -0.8, -0.2 + k * 0.28, 1.6 - k * 0.3, 0.12, 0.05); ctx.set_source_rgba(*C("#9aa8c8")); ctx.fill()
def ic_sunscreen(ctx, col):
    ctx.new_path(); rrect(ctx, -0.5, -0.8, 1.0, 1.7, 0.2); _fg(ctx, _vg("#ffd23f", "#f0a020")); ctx.new_path(); rrect(ctx, -0.3, -1.05, 0.6, 0.3, 0.08); _fg(ctx, C("#e8382f")); ctx.new_path(); ctx.arc(0, 0.05, 0.3, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
def ic_window(ctx, col):
    ctx.new_path(); rrect(ctx, -0.9, -1, 1.8, 2, 0.1); _fg(ctx, _vg("#a8dcff", "#e8f6ff"))
    ctx.new_path(); ctx.move_to(0, -1); ctx.line_to(0, 1); ctx.move_to(-0.9, 0); ctx.line_to(0.9, 0); ctx.set_line_width(0.1); ctx.set_source_rgba(*C("#d8dce8")); ctx.stroke()
    ctx.new_path(); rrect(ctx, -0.9, -1, 1.8, 2, 0.1); ctx.set_line_width(0.1); ctx.set_source_rgba(*C("#8a6a4a")); ctx.stroke()
def ic_spray(ctx, col):
    ctx.new_path(); rrect(ctx, -0.45, -0.1, 0.9, 1.1, 0.2); _fg(ctx, _vg("#c8f0ff", "#58b8e8")); ctx.new_path(); rrect(ctx, -0.25, -0.5, 0.5, 0.45, 0.1); _fg(ctx, C("#e8382f")); ctx.new_path(); ctx.move_to(-0.25, -0.35); ctx.line_to(-0.8, -0.35); ctx.set_line_width(0.2); ctx.set_source_rgba(*INK); ctx.stroke(); ctx.new_path(); ctx.move_to(-0.25, -0.35); ctx.line_to(-0.8, -0.35); ctx.set_line_width(0.1); ctx.set_source_rgba(*C("#e8382f")); ctx.stroke()
def ic_pump(ctx, col):
    ctx.new_path(); rrect(ctx, -0.6, -1, 1.2, 2, 0.15); _fg(ctx, _vg("#ff7a6a", "#d8302a")); ctx.new_path(); rrect(ctx, -0.4, -0.8, 0.8, 0.7, 0.08); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    ctx.new_path(); ctx.move_to(0.6, -0.5); ctx.curve_to(1.1, -0.4, 1.0, 0.5, 0.9, 0.7); ctx.set_line_width(0.14); ctx.set_source_rgba(*INK); ctx.stroke()
def ic_inbox(ctx, col):
    ctx.new_path(); rrect(ctx, -1, -0.8, 2, 1.6, 0.14); _fg(ctx, _vg("#ffffff", "#dfe5f2")); ctx.new_path(); ctx.move_to(-1, 0.1); ctx.line_to(-0.35, 0.1); ctx.line_to(-0.2, 0.45); ctx.line_to(0.2, 0.45); ctx.line_to(0.35, 0.1); ctx.line_to(1, 0.1); ctx.set_line_width(0.08); ctx.set_source_rgba(*INK); ctx.stroke()

def ic_diamond(ctx, col):
    ctx.new_path(); 
    for k, (px, py) in enumerate([(-0.75, -0.25), (-0.4, -0.8), (0.4, -0.8), (0.75, -0.25), (0, 0.95)]): (ctx.move_to if k == 0 else ctx.line_to)(px, py)
    ctx.close_path(); _fg(ctx, _vg("#c8fbff", "#1fc8e8"))
    ctx.new_path(); ctx.move_to(-0.75, -0.25); ctx.line_to(0.75, -0.25); ctx.move_to(-0.4, -0.8); ctx.line_to(-0.2, -0.25); ctx.line_to(0, 0.95); ctx.move_to(0.4, -0.8); ctx.line_to(0.2, -0.25); ctx.line_to(0, 0.95); ctx.set_line_width(0.05); ctx.set_source_rgba(0.1, 0.4, 0.55, 0.8); ctx.stroke()
def ic_pick(ctx, col):
    ctx.new_path(); ctx.move_to(-0.7, 0.8); ctx.line_to(0.5, -0.5); ctx.set_line_width(0.22); ctx.set_source_rgba(*INK); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.new_path(); ctx.move_to(-0.7, 0.8); ctx.line_to(0.5, -0.5); ctx.set_line_width(0.12); ctx.set_source_rgba(*C("#8a5a30")); ctx.stroke()
    ctx.new_path(); ctx.move_to(-0.2, -0.95); ctx.curve_to(0.6, -1.0, 1.1, -0.4, 1.0, 0.3); ctx.line_to(0.75, 0.15); ctx.curve_to(0.8, -0.3, 0.4, -0.65, -0.2, -0.65); ctx.close_path(); _fg(ctx, _vg("#9ee8f0", "#3aa8c0"))

def ic_laptop(ctx, col):
    ctx.new_path(); rrect(ctx, -0.8, -0.75, 1.6, 1.1, 0.1); _fg(ctx, C("#2a2d3a")); ctx.new_path(); rrect(ctx, -0.65, -0.6, 1.3, 0.8, 0.05); _fg(ctx, _vg("#9ad0ff", "#4a88e0"))
    ctx.new_path(); rrect(ctx, -1.05, 0.4, 2.1, 0.22, 0.1); _fg(ctx, _vg("#d0d6e6", "#8a92aa"))
def ic_qr(ctx, col):
    ctx.new_path(); rrect(ctx, -0.9, -0.9, 1.8, 1.8, 0.12); _fg(ctx, (1, 1, 1, 1))
    for bx, by in ((-0.7, -0.7), (0.2, -0.7), (-0.7, 0.2)):
        ctx.new_path(); rrect(ctx, bx, by, 0.5, 0.5, 0.04); ctx.set_source_rgba(*C("#1a1d2a")); ctx.fill(); ctx.new_path(); rrect(ctx, bx + 0.13, by + 0.13, 0.24, 0.24, 0.02); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    for bx, by in ((0.25, 0.25), (0.55, 0.3), (0.3, 0.6), (-0.05, 0.05), (0.05, -0.2), (-0.15, 0.5), (0.6, 0.6)):
        ctx.new_path(); rrect(ctx, bx, by, 0.18, 0.18, 0.02); ctx.set_source_rgba(*C("#1a1d2a")); ctx.fill()

ICONS = {k[3:]: v for k, v in dict(globals()).items() if k.startswith("ic_")}

def icon(ctx, name, x, y, size, rot=0.0, col=None):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(size, size)
    shadow(ctx, 0.08, 0.95, 0.9, 0.16, 0.22)
    ICONS[name](ctx, col); ctx.restore()

# ---------------------------------------------------------------- mascot: the duck
def duck(ctx, x, y, s, mood, t, flip=False, gaze=(0.0, 0.0)):
    """mood: 0 sad, 1 neutral, 2 happy, 3 shocked"""
    bob = 5 * math.sin(t * 3.2); sq = 1 + 0.03 * math.sin(t * 6.0)
    ctx.save(); ctx.translate(x, y + bob); ctx.scale(s * (-1 if flip else 1), s * sq)
    shadow(ctx, 0, 140, 130, 18, 0.3)
    for fx in (-30, 40): ctx.new_path(); ctx.move_to(fx, 95); ctx.line_to(fx, 135); ctx.set_line_width(14); ctx.set_source_rgba(*INK); ctx.stroke(); ctx.new_path(); ctx.move_to(fx - 16, 138); ctx.line_to(fx + 26, 138); ctx.set_line_width(14); ctx.stroke(); ctx.new_path(); ctx.move_to(fx, 95); ctx.line_to(fx, 135); ctx.set_line_width(8); ctx.set_source_rgba(*C("#ff9a2e")); ctx.stroke(); ctx.new_path(); ctx.move_to(fx - 14, 138); ctx.line_to(fx + 24, 138); ctx.stroke()
    ctx.new_path(); ctx.move_to(-110, -30); ctx.line_to(-170, -70); ctx.line_to(-120, 20); ctx.close_path(); fill_grad(ctx, C("#ffd23f"), 6)
    ctx.new_path(); ctx.save(); ctx.scale(1.25, 1.0); ctx.arc(0, 20, 100, 0, 6.3); ctx.restore(); fill_grad(ctx, lingrad(0, -80, 0, 120, [(0, C("#ffe680")), (1, C("#ffc21a"))]), 7)
    ctx.new_path(); ctx.save(); ctx.translate(-20, 30); ctx.rotate(-0.2 + 0.08 * math.sin(t * 5 + (0 if mood != 2 else 2))); ctx.scale(1.0, 0.6); ctx.arc(0, 0, 70, 0, 6.3); ctx.restore(); fill_grad(ctx, C("#ffcf40"), 5)
    hx, hy = 60, -105 + (6 if mood == 0 else 0)
    ctx.new_path(); ctx.arc(hx, hy, 78, 0, 6.3); fill_grad(ctx, lingrad(0, hy - 78, 0, hy + 78, [(0, C("#fff0a0")), (1, C("#ffd23f"))]), 7)
    ctx.new_path(); ctx.save(); ctx.translate(hx + 78, hy + 14 + (4 if mood == 0 else 0)); ctx.scale(1, 0.55 if mood != 3 else 0.9); ctx.arc(0, 0, 48 if mood != 3 else 34, 0, 6.3); ctx.restore(); fill_grad(ctx, lingrad(0, hy, 0, hy + 40, [(0, C("#ffb04a")), (1, C("#ff8a1e"))]), 6)
    ex, ey = hx + 28, hy - 18
    blink = (t % 3.4) > 3.28
    if mood == 2:
        ctx.new_path(); ctx.arc(ex, ey + 8, 14, math.pi + 0.3, 2 * math.pi - 0.3); ctx.set_line_width(7); ctx.set_source_rgba(*INK); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        ctx.new_path(); ctx.arc(hx + 12, hy + 28, 13, 0, 6.3); ctx.set_source_rgba(1, 0.5, 0.5, 0.55); ctx.fill()
    elif blink: ctx.new_path(); ctx.move_to(ex - 12, ey); ctx.line_to(ex + 12, ey); ctx.set_line_width(7); ctx.set_source_rgba(*INK); ctx.stroke()
    else:
        if mood == 3: ctx.new_path(); ctx.arc(ex, ey, 20, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(*INK); ctx.stroke()
        er = 9 if mood not in (0, 3) else (12 if mood == 0 else 6)
        ctx.new_path(); ctx.arc(ex + (3 if mood == 3 else 0) + 5 * gaze[0], ey + 4 * gaze[1], er, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill()
        if mood == 0:
            ctx.new_path(); ctx.arc(ex + 4 + 5 * gaze[0], ey + 4 * gaze[1] - 4, 4, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
            ctx.new_path(); ctx.move_to(ex - 18, ey - 20); ctx.line_to(ex + 16, ey - 30); ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    if mood == 0:
        u = (t * 0.8) % 1; ctx.new_path(); ctx.move_to(hx - 36, hy - 60 + u * 30); ctx.curve_to(hx - 48, hy - 40 + u * 30, hx - 28, hy - 40 + u * 30, hx - 36, hy - 60 + u * 30); ctx.set_source_rgba(0.5, 0.8, 1, 1 - u); ctx.fill()
    ctx.restore()

def duck_cute(ctx, x, y, s, mood, t, flip=False, gaze=(0.0, 0.0)):
    """Chibi duck: big round head, tiny body, big shiny eyes, blush, hair tuft. mood: 0 sad, 1 neutral, 2 happy, 3 shocked"""
    bob = 6 * math.sin(t * 3.2); sq = 1 + 0.035 * math.sin(t * 6.0)
    ctx.save(); ctx.translate(x, y + bob); ctx.scale(s * (-1 if flip else 1), s * sq)
    shadow(ctx, 0, 140, 120, 16, 0.3)
    for fx in (-38, 38):
        ctx.new_path(); ctx.save(); ctx.translate(fx, 122); ctx.scale(1.0, 0.45); ctx.arc(0, 0, 32, 0, 6.3); ctx.restore(); fill_grad(ctx, C("#ff9a2e"), 6)
    # tail tuft + body
    ctx.new_path(); ctx.move_to(-100, 20); ctx.line_to(-150, -10); ctx.line_to(-105, 65); ctx.close_path(); fill_grad(ctx, C("#ffd23f"), 6)
    ctx.new_path(); ctx.save(); ctx.scale(1.18, 1.0); ctx.arc(0, 45, 86, 0, 6.3); ctx.restore(); fill_grad(ctx, lingrad(0, -40, 0, 130, [(0, C("#ffe680")), (1, C("#ffc21a"))]), 7)
    ctx.new_path(); ctx.save(); ctx.translate(-72 if mood != 2 else -78, 45 - (18 if mood == 2 else 0)); ctx.rotate(-0.5 + 0.3 * math.sin(t * 6) * (1 if mood == 2 else 0.2)); ctx.scale(0.55, 1.0); ctx.arc(0, 0, 44, 0, 6.3); ctx.restore(); fill_grad(ctx, C("#ffcf40"), 5)
    hx, hy = 0, -72 + (8 if mood == 0 else 0)
    ctx.new_path(); ctx.save(); ctx.translate(hx, hy); ctx.scale(1.12, 1.0); ctx.arc(0, 0, 104, 0, 6.3); ctx.restore(); fill_grad(ctx, lingrad(0, hy - 104, 0, hy + 104, [(0, C("#fff3a8")), (1, C("#ffd23f"))]), 7)
    # hair tuft
    for dx, dr in ((-10, -0.5), (6, 0.1), (22, 0.6)):
        ctx.new_path(); ctx.save(); ctx.translate(hx + dx, hy - 100); ctx.rotate(dr); ctx.move_to(-9, 4); ctx.curve_to(-6, -30, 4, -36, 12, -34); ctx.curve_to(8, -20, 9, -8, 9, 4); ctx.close_path(); ctx.restore(); fill_grad(ctx, C("#ffe27a"), 5)
    # blush
    for bx in (-72, 72): ctx.new_path(); ctx.arc(hx + bx, hy + 34, 17, 0, 6.3); ctx.set_source_rgba(1, 0.45, 0.5, 0.6); ctx.fill()
    # eyes
    blink = (t % 3.4) > 3.28
    for ex in (-42, 42):
        cx, cy = hx + ex, hy + 2
        if mood == 2 or blink:
            ctx.new_path(); ctx.arc(cx, cy + 10, 18, math.pi + 0.35, 2 * math.pi - 0.35); ctx.set_line_width(8); ctx.set_source_rgba(*INK); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke(); continue
        if mood == 3: ctx.new_path(); ctx.arc(cx, cy, 27, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(*INK); ctx.stroke()
        r = 13 if mood == 3 else 22
        px, py = cx + 5 * gaze[0], cy + 4 * gaze[1] + (6 if mood == 0 else 0)
        ctx.new_path(); ctx.arc(px, py, r, 0, 6.3); ctx.set_source_rgba(*INK); ctx.fill()
        if mood != 3:
            ctx.new_path(); ctx.arc(px + 7, py - 8, 8, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
            ctx.new_path(); ctx.arc(px - 7, py + 8, 4, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
        if mood == 0:
            sgn = -1 if ex < 0 else 1
            ctx.new_path(); ctx.move_to(cx - sgn * 26, cy - 36 + 0); ctx.line_to(cx + sgn * 20, cy - 24 - 6 * 0); ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    # beak
    by = hy + 40
    ctx.new_path(); ctx.save(); ctx.translate(hx, by); ctx.scale(1, 0.62 if mood != 3 else 0.95); ctx.arc(0, 0, 34 if mood != 3 else 22, 0, 6.3); ctx.restore(); fill_grad(ctx, lingrad(0, by - 20, 0, by + 20, [(0, C("#ffb04a")), (1, C("#ff8a1e"))]), 6)
    if mood == 2: ctx.new_path(); ctx.arc(hx, by + 2, 12, 0.2, math.pi - 0.2); ctx.set_line_width(5); ctx.set_source_rgba(*INK); ctx.stroke()
    if mood == 0:
        u = (t * 0.8) % 1; ctx.new_path(); ctx.arc(hx - 62, hy + 40 + u * 40, 9, 0, 6.3); ctx.set_source_rgba(0.5, 0.8, 1, 1 - u); ctx.fill()
    ctx.restore()

# ---------------------------------------------------------------- full-screen scenes
def _rng(i, m): return ((i * 7919 + 13) * 104729) % m

def scene_cold(ctx, good, g):
    top, mid = ("#1a1038", "#ff9a5a") if good else ("#0a1230", "#2a3a6a")
    ctx.set_source(lingrad(0, 0, 0, 1250, [(0, C(top)), (1, C(mid))])); ctx.paint()
    for i in range(70):
        ctx.new_path(); ctx.arc(_rng(i, 1080), 60 + _rng(i + 99, 700), 1.5 + i % 3, 0, 6.3); ctx.set_source_rgba(1, 1, 1, (0.35 + 0.3 * math.sin(g * 2 + i)) * (0.4 if good else 1)); ctx.fill()
    mx, my = 850, 270
    gr = cairo.RadialGradient(mx, my, 20, mx, my, 330); gr.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.5); gr.add_color_stop_rgba(1, 1, 0.95, 0.8, 0); ctx.new_path(); ctx.arc(mx, my, 330, 0, 6.3); ctx.set_source(gr); ctx.fill()
    ctx.new_path(); ctx.arc(mx, my, 68, 0, 6.3); ctx.set_source_rgba(1, 0.97, 0.88, 1); ctx.fill()
    for col, base, pts in (("#3a4a7a" if not good else "#8a6a8a", 1150, [(-50, 0), (260, -330), (520, -60), (800, -380), (1130, -40)]), ("#c8d8f0" if not good else "#ffd8b0", 1250, [(-50, -40), (200, -200), (460, -30), (760, -230), (1130, -60)])):
        ctx.new_path(); ctx.move_to(-50, 1400)
        for px, py in pts: ctx.line_to(px, base + py)
        ctx.line_to(1130, 1400); ctx.close_path(); ctx.set_source_rgba(*C(col)); ctx.fill()
    ctx.set_source(lingrad(0, 1250, 0, 1920, [(0, C("#e8f0ff" if not good else "#ffe4c8")), (1, C("#6a7aa0" if not good else "#a06a60"))])); ctx.new_path(); ctx.move_to(0, 1280)
    for x in range(0, 1161, 40): ctx.line_to(x, 1270 + 18 * math.sin(x * 0.008))
    ctx.line_to(1080, 1920); ctx.line_to(0, 1920); ctx.close_path(); ctx.fill()
    for i in range(70):
        x = (_rng(i, 1100) + 25 * math.sin(g * 1.3 + i)) % 1080; y = (_rng(i + 5, 1920) + g * (70 + i % 7 * 14)) % 1920
        ctx.new_path(); ctx.arc(x, y, 3 + i % 4, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.75); ctx.fill()

def scene_street(ctx, good, g):
    top, mid = ("#3a3a7a", "#ffb36a") if good else ("#05060f", "#1a2040")
    ctx.set_source(lingrad(0, 0, 0, 1300, [(0, C(top)), (1, C(mid))])); ctx.paint()
    for layer, (col, hmin, hmax, off) in enumerate((("#161a30" if not good else "#3a3050", 380, 720, 0), ("#0a0c1a" if not good else "#241c38", 240, 520, 37))):
        x = -30 + off % 20
        i = 0
        while x < 1100:
            w = 90 + _rng(i + layer * 31, 90); h = hmin + _rng(i * 3 + layer, hmax - hmin)
            ctx.new_path(); ctx.rectangle(x, 1250 - h, w, h); ctx.set_source_rgba(*C(col)); ctx.fill()
            for wy in range(int(1250 - h + 24), 1220, 46):
                for wx in range(int(x + 14), int(x + w - 20), 34):
                    if _rng(wx + wy + layer, 100) < (14 if layer else 10): ctx.new_path(); ctx.rectangle(wx, wy, 16, 22); ctx.set_source_rgba(1, 0.85, 0.4, 0.55 if not good else 0.35); ctx.fill()
            x += w + 6; i += 1
    ctx.set_source(lingrad(0, 1250, 0, 1920, [(0, C("#1c2038" if not good else "#4a3a5a")), (1, C("#080a14" if not good else "#241a30"))])); ctx.new_path(); ctx.rectangle(0, 1250, 1080, 700); ctx.fill()
    lx, ly = 140, 1250
    cone = cairo.RadialGradient(lx + 60, ly + 40, 10, lx + 60, ly + 40, 700); cone.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.35); cone.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
    ctx.new_path(); ctx.move_to(lx + 40, 560); ctx.line_to(-100, 1920); ctx.line_to(700, 1920); ctx.line_to(lx + 80, 560); ctx.close_path(); ctx.set_source(cone); ctx.fill()
    ctx.new_path(); ctx.rectangle(lx, 560, 20, 700); ctx.set_source_rgba(*C("#0a0c14")); ctx.fill(); ctx.new_path(); ctx.rectangle(lx, 560, 110, 16); ctx.fill()
    ctx.new_path(); ctx.arc(lx + 100, 585, 20, 0, 6.3); ctx.set_source_rgba(1, 0.92, 0.6, 0.95); ctx.fill()

def scene_cafe(ctx, good, g):
    a, b = ("#6a4a2e", "#3a2418") if good else ("#3a1a28", "#1a0c14")
    ctx.set_source(lingrad(0, 0, 0, 1250, [(0, C(a)), (1, C(b))])); ctx.paint()
    ctx.new_path(); rrect(ctx, 120, 160, 840, 760, 30); ctx.set_source(lingrad(0, 160, 0, 920, [(0, C("#2a3a5a" if not good else "#7ab8e8")), (1, C("#10182a" if not good else "#c8e8ff"))])); ctx.fill_preserve(); ctx.set_line_width(14); ctx.set_source_rgba(*C("#1a0e08")); ctx.stroke()
    for i in range(16):
        x = 140 + (_rng(i, 800) + g * (8 + i % 4 * 3)) % 800; y = 200 + _rng(i + 40, 700); r = 30 + i % 5 * 14
        col = [(1, 0.4, 0.4), (1, 0.8, 0.3), (0.5, 0.8, 1), (1, 0.6, 0.9)][i % 4] if not good else [(1, 0.9, 0.5), (1, 0.8, 0.4), (0.8, 1, 0.8), (1, 1, 1)][i % 4]
        ctx.new_path(); ctx.arc(x, y, r, 0, 6.3); ctx.set_source_rgba(*col, 0.22); ctx.fill()
    ctx.set_source(lingrad(0, 1210, 0, 1920, [(0, C("#8a5a38" if good else "#5a3a30")), (1, C("#3a2014"))])); ctx.new_path(); ctx.rectangle(0, 1210, 1080, 710); ctx.fill()
    for k in range(1, 6): ctx.new_path(); ctx.move_to(0, 1210 + k * k * 24); ctx.line_to(1080, 1210 + k * k * 24); ctx.set_line_width(4); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.stroke()
    cx, cy = 880, 1180
    ctx.new_path(); ctx.move_to(cx - 60, cy - 90); ctx.line_to(cx + 60, cy - 90); ctx.line_to(cx + 44, cy + 28); ctx.line_to(cx - 44, cy + 28); ctx.close_path(); ctx.set_source_rgba(*C("#f4f0e8")); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.stroke()
    for q in range(3):
        u = (g * 0.5 + q / 3.0) % 1; ctx.new_path(); ctx.move_to(cx - 18 + q * 18, cy - 100 - u * 90); ctx.curve_to(cx - 40 + q * 18, cy - 130 - u * 90, cx + 4 + q * 18, cy - 150 - u * 90, cx - 14 + q * 18, cy - 190 - u * 90); ctx.set_line_width(7); ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - u)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def scene_mine(ctx, good, g):
    ctx.set_source(lingrad(0, 0, 0, 440, [(0, C("#ffcf8a" if good else "#7ec8ff")), (1, C("#fff0d0" if good else "#d8f0ff"))])); ctx.paint()
    B = 90
    for r in range(0, 17):
        y = 440 + r * B
        for c in range(0, 13):
            x = c * B; v = _rng(r * 31 + c, 100) / 100.0
            if r == 0: col = (0.30 + 0.06 * v, 0.62 + 0.08 * v, 0.22)
            elif y < 780: col = (0.48 + 0.08 * v, 0.31 + 0.06 * v, 0.19)
            elif y < 1250: col = (0.47 + 0.07 * v, 0.47 + 0.07 * v, 0.5 + 0.06 * v)
            else: col = (0.22 + 0.05 * v, 0.22 + 0.05 * v, 0.28 + 0.05 * v)
            ctx.new_path(); ctx.rectangle(x, y, B, B); ctx.set_source_rgba(*col, 1); ctx.fill()
            ctx.new_path(); ctx.rectangle(x + 1, y + 1, B - 2, B - 2); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(2); ctx.stroke()
            if y >= 1500 and _rng(r * 7 + c * 13, 100) < 16:
                for q in range(5):
                    ctx.new_path(); ctx.rectangle(x + 12 + _rng(q + c, 50), y + 10 + _rng(q * 3 + r, 50), 14, 14); ctx.set_source_rgba(0.45, 0.95, 1.0, 0.95); ctx.fill()
    if good:
        ctx.new_path(); ctx.rectangle(0, 1530, 1080, B); ctx.set_source_rgba(0.06, 0.06, 0.1, 1); ctx.fill()
    for lab, yy in (("Y 64", 575), ("Y 0", 1010), ("Y -59", 1545)):
        text(ctx, lab, 100, yy, 36, (1, 1, 1, 1), stroke=INK, sw=8, ink=False)

def scene_bedroom(ctx, good, g):
    a, b = ("#7a5a4a", "#3a2a30") if good else ("#141638", "#0a0a1e")
    ctx.set_source(lingrad(0, 0, 0, 1300, [(0, C(a)), (1, C(b))])); ctx.paint()
    ctx.new_path(); rrect(ctx, 640, 110, 340, 300, 24); ctx.set_source(lingrad(0, 110, 0, 410, [(0, C("#ffd89a" if good else "#10204a")), (1, C("#fff0c8" if good else "#2a3a6a"))])); ctx.fill_preserve(); ctx.set_line_width(12); ctx.set_source_rgba(*C("#0a0810")); ctx.stroke()
    ctx.new_path(); ctx.move_to(810, 110); ctx.line_to(810, 410); ctx.move_to(640, 260); ctx.line_to(980, 260); ctx.set_line_width(8); ctx.stroke()
    if good:
        ctx.new_path(); ctx.arc(730, 200, 46, 0, 6.3); ctx.set_source_rgba(1, 0.9, 0.4, 1); ctx.fill()
        for k in range(12):
            a0 = k * math.pi / 6 + g * 0.2; ctx.new_path(); ctx.move_to(730, 200); ctx.arc(730, 200, 150, a0, a0 + 0.12); ctx.close_path(); ctx.set_source_rgba(1, 0.95, 0.6, 0.18); ctx.fill()
    else:
        ctx.new_path(); ctx.arc(900, 190, 38, 0, 6.3); ctx.set_source_rgba(1, 0.97, 0.85, 1); ctx.fill(); ctx.new_path(); ctx.arc(914, 180, 34, 0, 6.3); ctx.set_source_rgba(*C("#10204a")); ctx.fill()
        for i in range(10): ctx.new_path(); ctx.arc(660 + _rng(i, 150), 140 + _rng(i + 7, 100), 2.5, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.5 + 0.4 * math.sin(g * 3 + i)); ctx.fill()
    ctx.set_source(lingrad(0, 1230, 0, 1920, [(0, C("#4a3a40" if good else "#1c1c34")), (1, C("#1a1420"))])); ctx.new_path(); ctx.rectangle(0, 1230, 1080, 690); ctx.fill()
    ctx.new_path(); rrect(ctx, 70, 1090, 940, 420, 50); ctx.set_source(lingrad(0, 1090, 0, 1510, [(0, C("#e8d8c8" if good else "#6a6aa8")), (1, C("#b8a0a0" if good else "#3a3a70"))])); ctx.fill_preserve(); ctx.set_line_width(8); ctx.set_source_rgba(*INK); ctx.stroke()
    ctx.new_path(); rrect(ctx, 110, 1030, 330, 150, 60); ctx.set_source_rgba(*C("#ffffff" if good else "#a8a8d8")); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*INK); ctx.stroke()
    ctx.new_path(); rrect(ctx, 70, 1250, 940, 260, 40); ctx.set_source(lingrad(0, 1250, 0, 1510, [(0, C("#ff9a6a" if good else "#4a4a98")), (1, C("#d86a4a" if good else "#2a2a60"))])); ctx.fill_preserve(); ctx.set_line_width(8); ctx.set_source_rgba(*INK); ctx.stroke()

def _daylight(ctx, good, x0, y0, x1, y1):
    if good:
        ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(x1, y0); ctx.line_to(x1 + 260, 1500); ctx.line_to(x0 - 80, 1500); ctx.close_path()
        gr = lingrad(0, y0, 0, 1500, [(0, (1, 0.95, 0.7, 0.35)), (1, (1, 0.95, 0.7, 0.0))]); ctx.set_source(gr); ctx.fill()

def scene_kitchen(ctx, good, g):
    a, b = ("#fff0d4", "#f0d4a8") if good else ("#f0e6d4", "#d8cab6")
    ctx.set_source(lingrad(0, 0, 0, 1300, [(0, C(a)), (1, C(b))])); ctx.paint()
    for r in range(0, 9):
        for c in range(0, 8):
            ctx.new_path(); ctx.rectangle(c * 140 + (70 if r % 2 else 0) - 70, 420 + r * 90, 138, 88); ctx.set_source_rgba(1, 1, 1, 0.22 if good else 0.14); ctx.fill()
    ctx.new_path(); ctx.rectangle(0, 90, 1080, 270); ctx.set_source(lingrad(0, 90, 0, 360, [(0, C("#b8864e" if good else "#a88058")), (1, C("#8a5a30" if good else "#7c5c40"))])); ctx.fill()
    for x in range(0, 1080, 270):
        ctx.new_path(); rrect(ctx, x + 14, 104, 242, 242, 14); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(5); ctx.stroke(); ctx.new_path(); ctx.arc(x + 230, 330, 10, 0, 6.3); ctx.set_source_rgba(*C("#f0e0c0")); ctx.fill()
    _daylight(ctx, good, 100, 360, 560, 1500)
    ctx.new_path(); ctx.rectangle(0, 1230, 1080, 110); ctx.set_source(lingrad(0, 1230, 0, 1340, [(0, C("#e8d4b0" if good else "#d8c8aa")), (1, C("#b89a70" if good else "#a89070"))])); ctx.fill()
    ctx.new_path(); ctx.rectangle(0, 1340, 1080, 580); ctx.set_source(lingrad(0, 1340, 0, 1920, [(0, C("#c8925a" if good else "#b08458")), (1, C("#7a5030" if good else "#6a5038"))])); ctx.fill()
    for x in range(0, 1080, 360):
        ctx.new_path(); rrect(ctx, x + 24, 1380, 312, 480, 18); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(6); ctx.stroke()
    if not good:
        ctx.new_path(); ctx.rectangle(0, 0, 1080, 1920); ctx.set_source_rgba(0.35, 0.4, 0.5, 0.05); ctx.fill()

def scene_desk(ctx, good, g):
    ctx.set_source(lingrad(0, 0, 0, 1300, [(0, C("#f4f0e6" if good else "#e6e4de")), (1, C("#e0d8c8" if good else "#cdcbc4"))])); ctx.paint()
    ctx.new_path(); rrect(ctx, 60, 90, 960, 300, 26); ctx.set_source(lingrad(0, 90, 0, 390, [(0, C("#6ac0ff" if good else "#9cc4ea")), (1, C("#d8f0ff" if good else "#dcecf8"))])); ctx.fill_preserve(); ctx.set_line_width(12); ctx.set_source_rgba(*C("#3a3028")); ctx.stroke()
    for i, (bx, bh) in enumerate([(100, 150), (190, 230), (300, 120), (400, 260), (520, 180), (630, 240), (740, 140), (830, 210)]):
        ctx.new_path(); ctx.rectangle(bx, 380 - min(bh, 250) * 0.8, 78, min(bh, 250) * 0.8); ctx.set_source_rgba(*C("#7a9ab8" if good else "#8a96a4")); ctx.fill()
    if good:
        ctx.new_path(); ctx.arc(900, 170, 44, 0, 6.3); ctx.set_source_rgba(1, 0.92, 0.5, 1); ctx.fill()
        for k in range(14):
            a0 = k * math.pi / 7 + g * 0.15; ctx.new_path(); ctx.move_to(900, 170); ctx.arc(900, 170, 330, a0, a0 + 0.1); ctx.close_path(); ctx.set_source_rgba(1, 0.95, 0.6, 0.15); ctx.fill()
        for i in range(3):
            x = (200 + i * 300 + g * 14) % 1000; ctx.new_path(); ctx.arc(x, 230 + i * 20, 34, 0, 6.3); ctx.arc(x + 36, 240 + i * 20, 28, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
    ctx.new_path(); ctx.move_to(540, 90); ctx.line_to(540, 390); ctx.move_to(60, 240); ctx.line_to(1020, 240); ctx.set_line_width(8); ctx.set_source_rgba(*C("#3a3028")); ctx.stroke()
    _daylight(ctx, good, 120, 390, 700, 1500)
    ctx.new_path(); ctx.rectangle(0, 1210, 1080, 80); ctx.set_source(lingrad(0, 1210, 0, 1290, [(0, C("#d8a870" if good else "#a88a68")), (1, C("#a87a48" if good else "#7a6048"))])); ctx.fill()
    ctx.new_path(); ctx.rectangle(0, 1290, 1080, 630); ctx.set_source(lingrad(0, 1290, 0, 1920, [(0, C("#8a5a34" if good else "#7a5a40")), (1, C("#4a2e1a" if good else "#4a3626"))])); ctx.fill()
    for x in range(0, 1080, 540):
        ctx.new_path(); rrect(ctx, x + 30, 1330, 480, 250, 16); ctx.set_source_rgba(0, 0, 0, 0.22); ctx.set_line_width(6); ctx.stroke()
    ctx.new_path(); rrect(ctx, 880, 1090, 90, 120, 14); ctx.set_source_rgba(*C("#c8683a")); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.stroke()
    for k, (dx, dy) in enumerate([(-30, -90), (0, -130), (30, -85), (-12, -60)]):
        ctx.new_path(); ctx.save(); ctx.translate(925, 1095); ctx.rotate(dx * 0.02); ctx.scale(0.6, 1); ctx.arc(dx, dy, 44, 0, 6.3); ctx.restore(); ctx.set_source_rgba(*C("#3fae5a" if good else "#4a8a58")); ctx.fill()

def scene_park(ctx, good, g):
    ctx.set_source(lingrad(0, 0, 0, 1100, [(0, C("#5ab8ff" if good else "#a8c4dc")), (1, C("#d8f2ff" if good else "#e4eef4"))])); ctx.paint()
    sx, sy = 880, 230
    if good:
        gr = cairo.RadialGradient(sx, sy, 20, sx, sy, 420); gr.add_color_stop_rgba(0, 1, 0.95, 0.6, 0.6); gr.add_color_stop_rgba(1, 1, 0.95, 0.6, 0); ctx.new_path(); ctx.arc(sx, sy, 420, 0, 6.3); ctx.set_source(gr); ctx.fill()
        ctx.new_path(); ctx.arc(sx, sy, 70, 0, 6.3); ctx.set_source_rgba(1, 0.95, 0.5, 1); ctx.fill()
    for i in range(5):
        x = (100 + i * 260 + g * (10 + i * 3)) % 1300 - 110; y = 150 + (i * 97) % 300
        for dx, dy, r in ((0, 0, 54), (60, 10, 44), (-58, 14, 40), (20, -24, 40)):
            ctx.new_path(); ctx.arc(x + dx, y + dy, r, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.9 if good else 0.7); ctx.fill()
    for col, base, amp in (("#6ac26a" if good else "#78a478", 1000, 60), ("#3fa84a" if good else "#5f9468", 1120, 90)):
        ctx.new_path(); ctx.move_to(0, 1920)
        for x in range(0, 1161, 40): ctx.line_to(x, base + amp * math.sin(x * 0.006 + (1 if base > 1050 else 0)))
        ctx.line_to(1080, 1920); ctx.close_path(); ctx.set_source_rgba(*C(col)); ctx.fill()
    for tx, ty, s in ((120, 1010, 1.0), (930, 1000, 1.15), (560, 1040, 0.7)):
        ctx.new_path(); ctx.rectangle(tx - 14 * s, ty - 120 * s, 28 * s, 140 * s); ctx.set_source_rgba(*C("#6a4a2c")); ctx.fill()
        for dx, dy, r in ((0, -170, 80), (-60, -120, 60), (60, -120, 60)):
            ctx.new_path(); ctx.arc(tx + dx * s, ty + dy * s, r * s, 0, 6.3); ctx.set_source_rgba(*C("#2f9a40" if good else "#4a8a56")); ctx.fill()
    ctx.new_path(); ctx.move_to(380, 1920); ctx.line_to(520, 1180); ctx.line_to(620, 1180); ctx.line_to(820, 1920); ctx.close_path(); ctx.set_source_rgba(*C("#e8d4a8" if good else "#cdbf9f")); ctx.fill()

def scene_living(ctx, good, g):
    a, b = ("#ffe8c8", "#f0c898") if good else ("#e8dccb", "#cdbfa8")
    ctx.set_source(lingrad(0, 0, 0, 1300, [(0, C(a)), (1, C(b))])); ctx.paint()
    ctx.new_path(); rrect(ctx, 80, 90, 420, 270, 20); ctx.set_source(lingrad(0, 90, 0, 360, [(0, C("#7ac8ff" if good else "#a8c8e0")), (1, C("#e0f4ff" if good else "#e4eef4"))])); ctx.fill_preserve(); ctx.set_line_width(12); ctx.set_source_rgba(*C("#5a3a22")); ctx.stroke()
    ctx.new_path(); ctx.move_to(290, 90); ctx.line_to(290, 360); ctx.move_to(80, 225); ctx.line_to(500, 225); ctx.set_line_width(8); ctx.stroke()
    _daylight(ctx, good, 90, 360, 480, 1500)
    ctx.new_path(); rrect(ctx, 640, 150, 300, 220, 14); ctx.set_source_rgba(*C("#f6e8d0")); ctx.fill_preserve(); ctx.set_line_width(10); ctx.set_source_rgba(*C("#7a5230")); ctx.stroke()
    ctx.new_path(); ctx.move_to(670, 330); ctx.curve_to(740, 230, 820, 290, 910, 200); ctx.set_line_width(10); ctx.set_source_rgba(*C("#4a9a6a")); ctx.stroke()
    ctx.set_source(lingrad(0, 1240, 0, 1920, [(0, C("#b8865a" if good else "#9a7a5a")), (1, C("#6a4a30"))])); ctx.new_path(); ctx.rectangle(0, 1240, 1080, 680); ctx.fill()
    ctx.new_path(); rrect(ctx, 60, 1000, 960, 360, 60); ctx.set_source(lingrad(0, 1000, 0, 1360, [(0, C("#5a8ac8" if good else "#6a86a8")), (1, C("#3a5a98" if good else "#4a627f"))])); ctx.fill_preserve(); ctx.set_line_width(8); ctx.set_source_rgba(*INK); ctx.stroke()
    for cx in (290, 700):
        ctx.new_path(); rrect(ctx, cx - 160, 1180, 320, 190, 40); ctx.set_source_rgba(*C("#6a9ad8" if good else "#7a96b8")); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*INK); ctx.stroke()

def scene_neon(ctx, good, g):
    a, b = ("#04101e", "#0a2a3a") if good else ("#10041e", "#2a0a2e")
    ctx.set_source(lingrad(0, 0, 0, 1920, [(0, C(a)), (1, C(b))])); ctx.paint()
    col = (0.2, 0.9, 1.0) if good else (1.0, 0.25, 0.65)
    for i in range(60):
        ctx.new_path(); ctx.arc(_rng(i, 1080), 40 + _rng(i + 9, 900), 1.5 + i % 3, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.3 + 0.3 * math.sin(g * 2 + i)); ctx.fill()
    gr = cairo.RadialGradient(540, 760, 40, 540, 760, 640); gr.add_color_stop_rgba(0, *col, 0.28); gr.add_color_stop_rgba(1, *col, 0)
    ctx.new_path(); ctx.arc(540, 760, 640, 0, 6.3); ctx.set_source(gr); ctx.fill()
    hy = 1180
    ctx.new_path(); ctx.rectangle(0, hy, 1080, 740); ctx.set_source(lingrad(0, hy, 0, 1920, [(0, (*col, 0.25)), (1, (0, 0, 0, 0.6))])); ctx.fill()
    ctx.set_line_width(3)
    for k in range(-12, 13):
        ctx.new_path(); ctx.move_to(540 + k * 20, hy); ctx.line_to(540 + k * 260, 1920); ctx.set_source_rgba(*col, 0.5); ctx.stroke()
    for j in range(9):
        t = ((j + (g * 0.35) % 1) / 9.0) ** 2; y = hy + t * 740
        ctx.new_path(); ctx.move_to(0, y); ctx.line_to(1080, y); ctx.set_source_rgba(*col, 0.5); ctx.stroke()
    ctx.new_path(); ctx.move_to(0, hy); ctx.line_to(1080, hy); ctx.set_line_width(5); ctx.set_source_rgba(*col, 0.9); ctx.stroke()

SCENES = dict(neon=scene_neon, living=scene_living, park=scene_park, kitchen=scene_kitchen, desk=scene_desk, bedroom=scene_bedroom, mine=scene_mine, cold=scene_cold, street=scene_street, cafe=scene_cafe)

# ---------------------------------------------------------------- backgrounds
def bg(ctx, theme, good, g, kind):
    if theme.get("scene"): SCENES[theme["scene"]](ctx, good, g); return
    a, b = theme["good"] if good else theme["bad"]
    ctx.set_source(lingrad(0, 0, 0, H, [(0, C(a)), (1, C(b))])); ctx.paint()
    pat = theme.get("pattern", "dots"); acc = C(theme.get("accent", "#ffd23f"))
    if pat == "dots":
        for q in range(12):
            x = (q * 211 + g * 6) % 1200 - 60; y = 300 + (q * 157) % 1400; ctx.new_path(); ctx.arc(x, y, 34 + q % 4 * 16, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.045); ctx.fill()
    elif pat == "rays":
        ctx.save(); ctx.translate(540, 900)
        for k in range(12):
            a0 = k * math.pi / 6 + g * 0.05; ctx.new_path(); ctx.move_to(0, 0); ctx.arc(0, 0, 1500, a0, a0 + 0.2); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.045); ctx.fill()
        ctx.restore()
    elif pat == "grid":
        ctx.set_line_width(2); ctx.set_source_rgba(1, 1, 1, 0.06)
        for k in range(0, 1200, 90): ctx.new_path(); ctx.move_to(k - (g * 10) % 90, 0); ctx.line_to(k - (g * 10) % 90, H); ctx.stroke()
        for k in range(0, 2000, 90): ctx.new_path(); ctx.move_to(0, k + (g * 10) % 90); ctx.line_to(W, k + (g * 10) % 90); ctx.stroke()
    elif pat == "waves":
        for L in range(5):
            ctx.new_path(); ctx.move_to(0, H)
            for x in range(0, W + 40, 40): ctx.line_to(x, 1300 + L * 90 + 24 * math.sin(x * 0.01 + g * (0.8 + L * 0.2) + L))
            ctx.line_to(W, H); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.035); ctx.fill()
    elif pat == "stripes":
        for k in range(-4, 14):
            x = k * 160 + (g * 20) % 160; ctx.new_path(); ctx.move_to(x, 0); ctx.line_to(x + 90, 0); ctx.line_to(x - 600, H); ctx.line_to(x - 690, H); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.03); ctx.fill()
    # ground glow behind mascot
    gr = cairo.RadialGradient(540, 1300, 20, 540, 1300, 520); gr.add_color_stop_rgba(0, *acc[:3], 0.18); gr.add_color_stop_rgba(1, *acc[:3], 0)
    ctx.new_path(); ctx.arc(540, 1300, 520, 0, 6.3); ctx.set_source(gr); ctx.fill()

# ---------------------------------------------------------------- primitives
def pop(ctx, x, y, t, lt, anim="none", rot=0.0, g=0.0):
    k = spring((lt - t) / 0.45)
    if k <= 0: return False
    ctx.translate(x, y)
    if anim == "float": ctx.translate(0, 10 * math.sin(g * 2.2 + x))
    if anim == "shake": ctx.translate(7 * math.sin(g * 30), 0)
    if anim == "pulse": k *= 1 + 0.06 * math.sin(g * 5)
    if anim == "spin": rot += g * 1.5
    ctx.rotate(rot); ctx.scale(max(k, .001), max(k, .001)); return True

def _fit(ctx, s, x, size):
    """scale the current transform down so text centred at x stays inside the safe width"""
    ctx.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    wd = ctx.text_extents(s)[4] + 30; maxw = 2 * (min(x, W - x) - 50)
    if wd > maxw > 0: k = maxw / wd; ctx.scale(k, k)

def focus_of(it):
    k = it[0]
    if k in ("icon", "stack", "text", "speech"): return (it[2], it[3])
    if k in ("card", "bar", "num", "chart", "ring", "gauge", "wipe", "phone", "wave", "sms", "lock"): return (it[1], it[2])
    return None

def draw_item(ctx, it, lt, g):
    kind = it[0]; o = it[-1] if isinstance(it[-1], dict) else {}; t = o.get("t", 0.3)
    ctx.save()
    if kind == "icon":
        _, name, x, y, size = it[:5]
        if pop(ctx, x, y, t, lt, o.get("a", "none"), o.get("rot", 0.0), g): icon(ctx, name, 0, 0, size, 0, o.get("col"))
    elif kind == "text":
        _, s, x, y, size, col = it[:6]
        if pop(ctx, x, y, t, lt, o.get("a", "none"), o.get("rot", 0.0), g): _fit(ctx, s, x, size); text(ctx, s, 0, 0, size, C(col) if isinstance(col, str) else col, stroke=INK if o.get("ink", True) else (0, 0, 0, 0), sw=o.get("sw", 11), ink=False)
    elif kind == "card":
        _, x, y, w, h, rows = it[:6]
        if pop(ctx, x, y, t, lt, o.get("a", "none"), o.get("rot", 0.0), g):
            shadow(ctx, 0, h / 2 + 10, w * .55, 22, 0.35); ctx.new_path(); rrect(ctx, -w / 2, -h / 2, w, h, 26); fill_grad(ctx, lingrad(0, -h / 2, 0, h / 2, [(0, (1, 1, 1, 1)), (1, C("#dde3f0"))]), 6)
            top = -h / 2
            if o.get("title"): ctx.new_path(); rrect(ctx, -w / 2, top, w, 64, 26); ctx.set_source_rgba(*C(o.get("tcol", "#2a86d1"))); ctx.fill(); text(ctx, o["title"], 0, top + 34, 32, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False); top += 70
            n = max(len(rows), 1); step = (h / 2 - top - 20) / n
            for j, r in enumerate(rows):
                yy = top + step * (j + 0.5) + 10; kk = spring((lt - t - 0.25 - 0.18 * j) / 0.35)
                if kk <= 0: continue
                ctx.save(); ctx.translate(0, yy); ctx.scale(max(kk, .001), max(kk, .001))
                col = C(r[2]) if len(r) > 2 else C("#2a2d3a")
                ctx.new_path(); ctx.arc(-w / 2 + 40, 0, 14, 0, 6.3); ctx.set_source_rgba(*col); ctx.fill()
                ctx.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(o.get("fs", 34))
                text(ctx, r[0], -w / 2 + 70 + ctx.text_extents(r[0])[4] / 2, 0, o.get("fs", 34), C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False)
                if len(r) > 1 and r[1]: text(ctx, r[1], w / 2 - 40 - ctx.text_extents(r[1])[4] / 2, 0, o.get("fs", 34), col, stroke=(0, 0, 0, 0), sw=0, ink=False)
                ctx.restore()
    elif kind == "bar":
        _, x, y, w, v0, v1, col = it[:7]; t0, t1 = o.get("t0", 0.5), o.get("t1", 1.8); hh = o.get("h", 34)
        if pop(ctx, x, y, t, lt, "none", 0, g):
            v = lerp(v0, v1, ease((lt - t0) / max(t1 - t0, .1)))
            ctx.new_path(); rrect(ctx, -w / 2, -hh / 2, w, hh, hh / 2); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(*INK); ctx.stroke()
            ctx.new_path(); rrect(ctx, -w / 2 + 4, -hh / 2 + 4, max(hh - 8, (w - 8) * clamp(v)), hh - 8, (hh - 8) / 2); ctx.set_source_rgba(*C(col)); ctx.fill()
            if o.get("label"): text(ctx, o["label"], 0, -hh - 14, o.get("fs", 34), (1, 1, 1, 1), stroke=INK, sw=8, ink=False)
    elif kind == "num":
        _, x, y, size, v0, v1, fmt, col = it[:8]; t0, t1 = o.get("t0", 0.5), o.get("t1", 1.8)
        if pop(ctx, x, y, t, lt, o.get("a", "none"), 0, g):
            v = lerp(v0, v1, ease((lt - t0) / max(t1 - t0, .1))); _fit(ctx, fmt % v1, x, size); text(ctx, fmt % v, 0, 0, size, C(col), stroke=INK, sw=o.get("sw", 14), ink=False)
    elif kind == "mark":
        _, name, x, y, size = it[:5]
        if pop(ctx, x, y, t, lt, "none", 0, g): icon(ctx, "check" if name == "check" else "cross", 0, 0, size)
    elif kind == "arrow":
        _, x0, y0, x1, y1, col = it[:6]; u = ease((lt - t) / 0.6)
        if u > 0:
            aw = o.get("w") if isinstance(o.get("w"), (int, float)) else 16
            ex, ey = lerp(x0, x1, u), lerp(y0, y1, u); a = math.atan2(y1 - y0, x1 - x0)
            ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(ex, ey); ctx.set_line_width(aw); ctx.set_source_rgba(*INK); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke_preserve(); ctx.set_line_width(aw - 7); ctx.set_source_rgba(*C(col)); ctx.stroke()
            ctx.new_path(); ctx.move_to(ex, ey); ctx.line_to(ex - 44 * math.cos(a - 0.5), ey - 44 * math.sin(a - 0.5)); ctx.line_to(ex - 44 * math.cos(a + 0.5), ey - 44 * math.sin(a + 0.5)); ctx.close_path(); fill_grad(ctx, C(col), 5)
    elif kind == "chart":
        _, x, y, w, h, pts, col = it[:7]; t0, t1 = o.get("t0", 0.5), o.get("t1", 2.0)
        if pop(ctx, x, y, t, lt, "none", 0, g):
            ctx.new_path(); rrect(ctx, -w / 2, -h / 2, w, h, 22); fill_grad(ctx, lingrad(0, -h / 2, 0, h / 2, [(0, (1, 1, 1, 1)), (1, C("#dde3f0"))]), 6)
            u = ease((lt - t0) / max(t1 - t0, .1)); n = len(pts); ctx.save(); ctx.new_path(); ctx.rectangle(-w / 2 + 6, -h / 2, (w - 12) * u, h); ctx.clip()
            ctx.new_path()
            for k, p in enumerate(pts): px = -w / 2 + 30 + (w - 60) * k / (n - 1); py = h / 2 - 30 - (h - 60) * p; (ctx.move_to if k == 0 else ctx.line_to)(px, py)
            ctx.set_line_width(12); ctx.set_source_rgba(*INK); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*C(col)); ctx.stroke(); ctx.restore()
    elif kind == "ring":
        _, x, y, r, v0, v1, col = it[:7]; t0, t1 = o.get("t0", 0.5), o.get("t1", 2.0)
        if pop(ctx, x, y, t, lt, "none", 0, g):
            v = lerp(v0, v1, ease((lt - t0) / max(t1 - t0, .1))); ctx.new_path(); ctx.arc(0, 0, r, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*INK); ctx.stroke()
            ctx.new_path(); ctx.arc(0, 0, r * 0.78, -math.pi / 2, -math.pi / 2 + 6.2832 * clamp(v)); ctx.set_line_width(r * 0.22); ctx.set_source_rgba(*C(col)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
            if o.get("label"):
                lab_ = o["label"] % (v * o.get("scale", 100)) if "%" in o["label"] else o["label"]; ctx.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(r * 0.5)
                fsz = r * 0.5 * min(1.0, r * 1.15 / max(ctx.text_extents(lab_)[4], 1)); text(ctx, lab_, 0, 2, fsz, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False)
    elif kind == "stack":
        _, name, x, y, size, n, dx, dy = it[:8]
        for q in range(n):
            ctx.save()
            if pop(ctx, x + dx * q, y + dy * q, t + 0.12 * q, lt, o.get("a", "none"), 0, g + q * 0.3): icon(ctx, name, 0, 0, size)
            ctx.restore()
    elif kind == "phone":
        _, x, y, s, rows = it[:5]
        if pop(ctx, x, y, t, lt, o.get("a", "none"), o.get("rot", 0.0), g):
            ctx.scale(s, s); shadow(ctx, 0, 330, 190, 26, 0.35); ctx.new_path(); rrect(ctx, -170, -320, 340, 640, 44); fill_grad(ctx, lingrad(0, -320, 0, 320, [(0, C("#4a4f6a")), (1, C("#1a1c28"))]), 7)
            ctx.new_path(); rrect(ctx, -150, -290, 300, 580, 26); ctx.set_source(lingrad(0, -290, 0, 290, [(0, C(o.get("sc", "#e8f0ff"))), (1, C("#c0d0f0"))])); ctx.fill()
            for j, r in enumerate(rows):
                kk = spring((lt - t - 0.3 - 0.2 * j) / 0.35)
                if kk <= 0: continue
                ctx.save(); ctx.translate(0, -230 + j * 90); ctx.scale(max(kk, .001), max(kk, .001)); ctx.new_path(); rrect(ctx, -126, -34, 252, 68, 16); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill(); col = C(r[1]) if len(r) > 1 else C("#2a86d1")
                ctx.new_path(); ctx.arc(-92, 0, 16, 0, 6.3); ctx.set_source_rgba(*col); ctx.fill(); text(ctx, r[0], 20, 2, 26, C("#2a2d3a"), stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
    elif kind == "speech":
        _, txt, x, y, w = it[:5]; col = C(o.get("col", "#ffffff")); hh = o.get("h", 110)
        if pop(ctx, x, y, t, lt, o.get("a", "none"), o.get("rot", 0.0), g):
            ctx.new_path(); rrect(ctx, -w / 2, -hh / 2, w, hh, 36); ctx.move_to(-30, hh / 2 - 4); ctx.line_to(-60, hh / 2 + 44); ctx.line_to(10, hh / 2 - 4); fill_grad(ctx, col, 6)
            text(ctx, txt, 0, 2, o.get("fs", 42), C(o.get("tc", "#2a2d3a")), stroke=(0, 0, 0, 0), sw=0, ink=False)
    elif kind == "sms":
        _, x, y, w, bubs = it[:5]; hh = o.get("h", 700); allv = o.get("all", False); flags = o.get("fl", {})
        if pop(ctx, x, y, t, lt, o.get("a", "none"), o.get("rot", 0.0), g):
            ctx.new_path(); rrect(ctx, -w / 2, -hh / 2, w, hh, 58); ctx.set_source_rgba(*C("#0b0d16")); ctx.fill_preserve(); ctx.set_line_width(8); ctx.set_source_rgba(*INK); ctx.stroke()
            ctx.new_path(); rrect(ctx, -w / 2 + 14, -hh / 2 + 14, w - 28, hh - 28, 46); ctx.set_source_rgba(*C("#1b1f30")); ctx.fill()
            ctx.new_path(); rrect(ctx, -w / 2 + 14, -hh / 2 + 14, w - 28, 92, 46); ctx.set_source_rgba(*C("#272c44")); ctx.fill()
            text(ctx, o.get("who", "Unknown number"), 0, -hh / 2 + 62, 34, C("#cfd6ee"), stroke=(0, 0, 0, 0), sw=0, ink=False)
            yy = -hh / 2 + 150
            for j, b in enumerate(bubs):
                lines = b.split("|"); bh = 46 * len(lines) + 34
                kk = 1.0 if allv else spring((lt - 0.25 - 0.4 * j) / 0.3)
                if kk > 0:
                    ctx.save(); ctx.translate(-w / 2 + 40, yy + bh / 2); ctx.scale(max(kk, .001), max(kk, .001))
                    ctx.new_path(); rrect(ctx, 0, -bh / 2, w - 130, bh, 28); ctx.set_source_rgba(*C("#e8ebf5")); ctx.fill()
                    for li, ln in enumerate(lines): text(ctx, ln, (w - 130) / 2, -bh / 2 + 17 + 46 * li + 24, 35, C("#222638"), stroke=(0, 0, 0, 0), sw=0, ink=False)
                    ft = flags.get(j, flags.get(str(j)))
                    if ft is not None and lt >= ft:
                        pk = 1 + 0.03 * math.sin(lt * 12)
                        ctx.new_path(); rrect(ctx, -6, -bh / 2 - 6, w - 118, bh + 12, 32); ctx.set_line_width(9); ctx.set_source_rgba(*C("#ff3b3b")); ctx.stroke()
                        ctx.new_path(); ctx.arc(w - 130, -bh / 2, 30 * pk, 0, 6.3); ctx.set_source_rgba(*C("#ff3b3b")); ctx.fill(); text(ctx, "!", w - 130, -bh / 2 + 2, 40, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
                    ctx.restore()
                yy += bh + 26
    elif kind == "lock":
        _, x, y, w, notifs = it[:5]; n = len(notifs); hh = o.get("h", 190 + 168 * n + 30); flags = o.get("fl", {})
        if pop(ctx, x, y, t, lt, o.get("a", "none"), o.get("rot", 0.0), g):
            ctx.new_path(); rrect(ctx, -w / 2, -hh / 2, w, hh, 58); ctx.set_source_rgba(*C("#05060c")); ctx.fill_preserve(); ctx.set_line_width(8); ctx.set_source_rgba(*INK); ctx.stroke()
            ctx.new_path(); rrect(ctx, -w / 2 + 14, -hh / 2 + 14, w - 28, hh - 28, 46); ctx.set_source(lingrad(0, -hh / 2, 0, hh / 2, [(0, C("#2b3a8a")), (1, C("#7a3f9a"))])); ctx.fill()
            text(ctx, o.get("time", "9:41"), 0, -hh / 2 + 100, 96, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
            for j, nt in enumerate(notifs):
                app, title, body, when = nt; ny = -hh / 2 + 190 + 168 * j + 74
                kk = spring((lt - 0.12 - 0.35 * j) / 0.3) if not o.get("all") else 1.0
                if kk <= 0: continue
                ctx.save(); ctx.translate(0, ny); ctx.scale(max(kk, .001), max(kk, .001))
                ctx.new_path(); rrect(ctx, -w / 2 + 34, -74, w - 68, 148, 30); ctx.set_source_rgba(0.94, 0.94, 0.97, 0.94); ctx.fill()
                ctx.new_path(); rrect(ctx, -w / 2 + 54, -56, 56, 56, 15); ctx.set_source_rgba(*C("#34c759")); ctx.fill()
                text(ctx, app, -w / 2 + 112 + 80, -42, 26, C("#5a6078"), stroke=(0, 0, 0, 0), sw=0, ink=False); text(ctx, when, w / 2 - 96, -42, 24, C("#8a90a8"), stroke=(0, 0, 0, 0), sw=0, ink=False)
                text(ctx, title, 30, -8, 36, C("#14172a"), stroke=(0, 0, 0, 0), sw=0, ink=False)
                for li, ln in enumerate(body.split("|")): text(ctx, ln, 30, 28 + 34 * li, 31, C("#2a2e44"), stroke=(0, 0, 0, 0), sw=0, ink=False)
                ft = flags.get(j, flags.get(str(j)))
                if ft is not None and lt >= ft:
                    pk = 1 + 0.03 * math.sin(lt * 12)
                    ctx.new_path(); rrect(ctx, -w / 2 + 28, -80, w - 56, 160, 34); ctx.set_line_width(9); ctx.set_source_rgba(*C("#ff3b3b")); ctx.stroke()
                    ctx.new_path(); ctx.arc(w / 2 - 34, -80, 30 * pk, 0, 6.3); ctx.set_source_rgba(*C("#ff3b3b")); ctx.fill(); text(ctx, "!", w / 2 - 34, -78, 40, (1, 1, 1, 1), stroke=(0, 0, 0, 0), sw=0, ink=False)
                ctx.restore()
    elif kind == "wave":
        _, x, y, w, hh, speed, amp, col = it[:8]
        if pop(ctx, x, y, t, lt, "none", 0, g):
            ctx.new_path(); rrect(ctx, -w / 2, -hh / 2, w, hh, 24); ctx.set_source_rgba(0.05, 0.08, 0.2, 0.75); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.stroke()
            ctx.new_path()
            for q in range(0, int(w - 40), 6):
                px = -w / 2 + 20 + q; py = amp * (hh / 2 - 14) * math.sin(q * 0.05 * speed + g * 9 * speed) * math.sin(q * 0.011 + 1)
                (ctx.move_to if q == 0 else ctx.line_to)(px, py)
            ctx.set_line_width(7); ctx.set_source_rgba(*C(col)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    elif kind == "gauge":
        _, x, y, r, v0, v1, col = it[:7]; t0, t1 = o.get("t0", 0.5), o.get("t1", 1.8)
        if pop(ctx, x, y, t, lt, "none", 0, g):
            v = lerp(v0, v1, ease((lt - t0) / max(t1 - t0, .1)))
            ctx.new_path(); ctx.arc(0, 0, r, math.pi, 2 * math.pi); ctx.close_path(); fill_grad(ctx, (1, 1, 1, 1), 6)
            for q, c in enumerate(("#2fcf6a", "#ffd23f", "#ff5a4a")): ctx.new_path(); ctx.arc(0, 0, r * 0.8, math.pi + q * math.pi / 3, math.pi + (q + 1) * math.pi / 3); ctx.set_line_width(r * 0.18); ctx.set_source_rgba(*C(c)); ctx.stroke()
            a = math.pi + math.pi * clamp(v) + 0.03 * math.sin(g * 20) * (1 if v > .8 else 0); ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(r * 0.7 * math.cos(a), r * 0.7 * math.sin(a)); ctx.set_line_width(10); ctx.set_source_rgba(*INK); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
            ctx.new_path(); ctx.arc(0, 0, 14, 0, 6.3); fill_grad(ctx, C("#2a2d3a"), 4)
            if o.get("label"): text(ctx, o["label"], 0, 44, r * 0.34, (1, 1, 1, 1), stroke=INK, sw=8, ink=False)
    elif kind == "wipe":
        _, x, y, size, d0, d1 = it[:6]; t0, t1 = o.get("t0", 0.5), o.get("t1", 1.8)
        if pop(ctx, x, y, t, lt, o.get("a", "none"), 0, g):
            u = ease((lt - t0) / max(t1 - t0, .1)); dirt = lerp(d0, d1, u); ctx.scale(size, size)
            ICONS["window"](ctx, None); ctx.save(); ctx.new_path(); rrect(ctx, -0.9, -1, 1.8, 2, 0.1); ctx.clip(); rnd = random.Random(4)
            for k in range(11):
                yy = -1.0 + k * 0.2 + rnd.uniform(-.05, .05); ctx.new_path(); ctx.move_to(-1, yy); ctx.line_to(1, yy + 0.35 + rnd.uniform(-.1, .1)); ctx.set_line_width(0.13); ctx.set_source_rgba(0.86, 0.82, 0.7, 0.62 * dirt); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
            ctx.restore()
            if d1 < d0 and 0 < u < 1: ctx.new_path(); ctx.move_to(-0.9 + 1.8 * u, -1); ctx.line_to(-0.9 + 1.8 * u, 1); ctx.set_line_width(0.1); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.stroke()
            if d1 == 0 and u >= 1:
                for q in range(4): sx = -0.6 + q * 0.4; ctx.save(); ctx.translate(sx, -0.5 + 0.5 * math.sin(g * 3 + q)); ctx.scale(0.18, 0.18); ctx.new_path(); ctx.move_to(0, -1); ctx.curve_to(0, 0, 0, 0, 1, 0); ctx.curve_to(0, 0, 0, 0, 0, 1); ctx.curve_to(0, 0, 0, 0, -1, 0); ctx.curve_to(0, 0, 0, 0, 0, -1); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill(); ctx.restore()
    elif kind == "burst":
        _, x, y, r = it[:4]; u = (lt - t) / 0.7
        if 0 < u < 1:
            for q in range(10):
                a = q * 0.628 + 0.3; d = r * ease(u); ctx.new_path(); ctx.arc(x + d * math.cos(a), y + d * math.sin(a), 10 * (1 - u) + 2, 0, 6.3); ctx.set_source_rgba(*C(o.get("col", "#ffd23f"))[:3], 1 - u); ctx.fill()
    ctx.restore()

def sparkles(ctx, g, y0=520, span=700):
    kit.sparkles(ctx, g, 14, y0, span)

def transition(ctx, lt, acc):
    if lt > 0.3: return
    u = lt / 0.3; ctx.save(); x = lerp(-300, W + 300, ease(u)); ctx.new_path(); ctx.move_to(x - 200, 0); ctx.line_to(x + 100, 0); ctx.line_to(x - 100, H); ctx.line_to(x - 400, H); ctx.close_path(); ctx.set_source_rgba(*acc[:3], 0.55 * (1 - u)); ctx.fill(); ctx.restore()

# ---------------------------------------------------------------- video driver
ANIM = ("num", "bar", "chart", "gauge", "ring", "wipe", "wave")
def apply_sync(items, sync):
    """sync: list of trigger words, one per item (None = keep fixed timing); animated items also start their motion on the word"""
    out = []
    for k, it in enumerate(items):
        wd = sync[k] if sync and k < len(sync) else None
        if wd:
            o = dict(it[-1]) if isinstance(it[-1], dict) else {}
            o["w"] = wd
            if it[0] in ANIM: o.setdefault("w0", wd)
            it = (tuple(it[:-1]) if isinstance(it[-1], dict) else tuple(it)) + (o,)
        out.append(it)
    return out

def shots_items(spec):
    sy = getattr(spec, "SYNC", None); out = []
    for k, its in enumerate(spec.SHOTS):
        out.append(None if its is None else apply_sync(its, sy[k] if sy else None))
    return out

def prep_items(items, words):
    """resolve word-triggered timings: {"w": "salt"} -> t = when the voice says that word (+caption offset); "w0"/"w1" likewise for t0/t1 spans"""
    def when(wd, nth=0):
        n = 0
        for (w, a, b) in (words or []):
            if w.strip(".,!?;:").lower() == wd.lower():
                if n == nth: return a + VO_OFF
                n += 1
        return None
    out = []
    for idx_, it in enumerate(items):
        o = it[-1] if isinstance(it[-1], dict) else None
        if o and ("w" in o or "w0" in o or "w1" in o):
            o = dict(o)
            if "w" in o and idx_ > 0:
                t = when(o["w"], o.get("n", 0))
                if t is not None: o["t"] = t
            if "w0" in o:
                t = when(o["w0"], o.get("n0", 0))
                if t is not None: o["t0"] = t
            if "w1" in o:
                t = when(o["w1"], o.get("n1", 0))
                if t is not None: o["t1"] = t
            it = tuple(it[:-1]) + (o,)
        out.append(it)
    return out

def auto_sfx(ids, spec=None, D=None):
    """Static pattern per shot kind; with a spec, effects are synced to the item events (check=ding, cross=buzz, counters=coin, burst=sparkle)."""
    base = {"hook": [(0.0, "riser")], "m1": [(0.15, "whoosh")], "m2": [(0.15, "whoosh")], "m3": [(0.15, "whoosh")], "f1": [(0.15, "whoosh")], "f2": [(0.15, "whoosh")], "f3": [(0.15, "whoosh")],
            "res": [(0.2, "sparkle"), (1.4, "grow")], "end": [(0.15, "whoosh"), (2.2, "buzz")]}
    out = {}
    for idx, (k, sid) in enumerate(zip(KINDS, ids)):
        ev = list(base[k])
        if spec is None:
            ev += {"hook": [(2.2, "buzz")], "m1": [(1.5, "buzz")], "m2": [(1.5, "buzz")], "m3": [(1.5, "buzz")], "f1": [(1.3, "ding")], "f2": [(1.3, "ding")], "f3": [(1.3, "ding")], "res": [(0.8, "ding")], "end": []}[k]
        else:
            ss_ = shots_items(spec); its = ss_[idx] if ss_[idx] is not None else ss_[0]
            if D:
                try: its = prep_items(its, json.load(open(os.path.join(D, "vo.json")))[idx].get("words"))
                except Exception: pass
            first_icon = True
            for it in its:
                o = it[-1] if isinstance(it[-1], dict) else {}; t = o.get("t", 0.3)
                if it[0] == "mark": ev.append((t + 0.05, "ding" if it[1] == "check" else "buzz"))
                elif it[0] in ("num", "chart", "wave", "gauge", "ring"): ev.append((o.get("t0", 0.5), "coin" if it[0] == "num" else "pop"))
                elif it[0] == "burst": ev.append((t, "sparkle"))
                elif it[0] in ("icon", "card", "phone", "speech", "wipe", "stack") and first_icon: ev.append((t, "pop")); first_icon = False
            if k == "res": ev.append((0.8, "ding"))
            if k == "hook": ev.append((2.2, "buzz"))
            if k == "hook" and getattr(spec, "HOOKSFX", False): ev += [(0.0, "buzz"), (0.25, "ding")]
        ev.sort(); keep = []
        for t, n in ev:
            if keep and abs(t - keep[-1][0]) < 0.1 and n == keep[-1][1]: continue
            keep.append((t, n))
        out[sid] = keep
    return out

def run(D, spec):
    shots, TOTAL = kit.load(D)
    assert len(shots) == 9, "ez videos need exactly 9 lines"
    theme = spec.THEME; items = shots_items(spec)
    if items[8] is None: items[8] = items[0]
    items = [prep_items(its, shots[k].get("words")) for k, its in enumerate(items)]
    if getattr(spec, "LOOP", True):
        def _pre(it):
            o = dict(it[-1]) if isinstance(it[-1], dict) else {}; o["t"] = -5; o.pop("w", None); return (tuple(it[:-1]) if isinstance(it[-1], dict) else tuple(it)) + (o,)
        first = _pre(items[0][0]); items[0] = [first] + list(items[0][1:]); items[8] = [first]
    def frame(ctx, i, lt, fno=0, cover=False):
        s = shots[i]; kind = KINDS[i]; g = s["start"] + lt; good = kind in GOOD
        bg(ctx, theme, good, g, kind)
        z = 1.0 + 0.05 * max(0, 1 - lt / 0.2) ** 2 + getattr(spec, "PUSH", 0.0) * min(1.0, lt / max(s["dur"], 0.1))
        ctx.save(); ctx.translate(W / 2, 950); ctx.scale(z, z); ctx.translate(-W / 2, -950)
        nm = getattr(spec, "NO_MASCOT", False)
        if nm: ctx.save(); ctx.translate(540, 830); ctx.scale(1.3, 1.3); ctx.translate(-540, -700)
        if kind in ("hook", "end"): ctx.save(); ctx.translate(0, 80)
        ctx.save(); ctx.translate(0, getattr(spec, "YSHIFT", 0))
        for it in items[i]: draw_item(ctx, it, 2.2 if cover else lt, g)
        ctx.restore()
        if kind in ("hook", "end"): ctx.restore()
        if nm: ctx.restore()
        mx, my, ms = getattr(spec, "MASCOT", (540, 1235, 1.15)); mood = spec.MOODS[i]
        yo = xo = 0.0
        if kind in GOOD and 1.3 < lt < 1.8: u = (lt - 1.3) / 0.5; yo = -70 * 4 * u * (1 - u)
        if kind in ("m1", "m2", "m3") and 1.4 < lt < 2.1: xo = 9 * math.sin(lt * 42) * (2.1 - lt)
        gz = (0.0, 0.0)
        for it_ in items[i]:
            f_ = focus_of(it_)
            if f_: gz = (clamp((f_[0] - mx) / 350.0, -1, 1), clamp((f_[1] - my) / 600.0, -1, 0.2)); break
        if not nm: (duck_cute if getattr(spec, "CUTE", False) else duck)(ctx, mx + xo, my + yo, ms, mood, g, False, gz)
        if kind == "res": sparkles(ctx, g)
        ctx.restore()
        if kind == "res" and getattr(spec, "RESULT", None):
            k = spring((lt - 0.5) / 0.45)
            if k > 0:
                ctx.save(); ctx.translate(540, 450); ctx.scale(max(k, .001), max(k, .001)); wd = 60 + 25 * len(spec.RESULT)
                ctx.new_path(); rrect(ctx, -wd / 2, -44, wd, 88, 44); ctx.set_source(lingrad(0, -44, 0, 44, [(0, C("#ffe680")), (1, C("#f0b020"))])); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgba(*INK); ctx.stroke()
                text(ctx, spec.RESULT, 0, 3, 46, INK, stroke=(0, 0, 0, 0), sw=0, ink=False); ctx.restore()
        lab = spec.LABELS[i]
        if lab: label2(ctx, lab, 540, 330, "#1fa85a" if good else "#e8382f", lt - 1.0, getattr(spec, "LABEL_SIZE", 64), -0.03)
        if kind == "end" and getattr(spec, "LOOP", True) and not getattr(spec, "HOOKTEXT", None):
            al = ease((lt - (s["dur"] - 1.0)) / 0.7)
            if al > 0: kit.bigtext(ctx, [(spec.TITLE[0], 400, 112, (1, 1, 1, 1)), (spec.TITLE[1], 515, 70, C(theme.get("accent", "#ffd23f")))], 3.0, 99, alpha=al)
        hs = getattr(spec, "HOOKSCALE", 1.0)
        ht = getattr(spec, "HOOKTEXT", None)
        if ht and kind == "hook": kit.bigtext(ctx, [(a, b, c, C(d)) for a, b, c, d in ht], (lt + 0.35) if not cover else 0.8, 2.6 if not cover else 99)
        elif kind in ("hook",) or (cover and kind == "hook"): kit.bigtext(ctx, [(spec.TITLE[0], 400, int(112 * hs), (1, 1, 1, 1)), (spec.TITLE[1], 400 + int(115 * hs), int(70 * hs), C(theme.get("accent", "#ffd23f")))], lt if not cover else 0.8, 2.2 if not cover else 99)
        fl = getattr(spec, "FLASH", {}).get(i)
        if fl and not cover:
            if lt < 0.18: ctx.save(); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, 0.55 * (1 - lt / 0.18)); ctx.fill(); ctx.restore()
            if lt < 1.6:
                ctx.save(); ctx.translate(9 * math.sin(lt * 60) * max(0, 0.7 - lt), 0); kit.bigtext(ctx, [(fl, 590, 110, C("#ff3b3b"))], lt, 1.2); ctx.restore()
        q = getattr(spec, "QUESTION", None)
        if q and kind == "end" and not cover:
            qq = lt - 0.2
            if qq > 0: kit.bigtext(ctx, [(q[0], 300, 78, (1, 1, 1, 1))] + [(o, 410 + 110 * n_, 90, C(c_)) for n_, (o, c_) in enumerate(q[1])], qq, s["dur"] - 1.5, 1.0)
        if cover: return
        if kind not in ("res",) and getattr(spec, "HUD_Y", 1610) is not None: kit.hudbar(ctx, spec.HUD[0], lerp(spec.HUD[1][max(i - 1, 0)], spec.HUD[1][i], ease(lt / 1.0)), y=getattr(spec, "HUD_Y", 1610))
        badges = {s_["id"]: v for s_, v in zip(shots, [None] + [(t_, 0 if q_ < 3 else 1) for q_, t_ in enumerate(getattr(spec, "BADGES", ["MISTAKE 1", "MISTAKE 2", "MISTAKE 3", "FIX 1", "FIX 2", "FIX 3", "WEEKS LATER"]))] + [None]) if v}
        if FEATURES["trans"]: transition(ctx, lt, C(theme.get("accent", "#ffd23f")))
        kit.overlay(ctx, shots, i, lt, fno, TOTAL, badges, cap_y=getattr(spec, "CAP_Y", 1500), cap_size=getattr(spec, "CAPSIZE", 72), top_dy=getattr(spec, "TOP_DY", 0))
    return shots, TOTAL, frame

def main(D, spec):
    shots, TOTAL, frame = run(D, spec)
    if sys.argv[1] == "cover":
        os.makedirs(os.path.join(D, "scenes"), exist_ok=True)
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf); frame(ctx, 0, 1.0, 0, cover=True); surf.write_to_png(os.path.join(D, "cover.png")); return
    kit.main(D, shots, frame); print("total", round(TOTAL, 2))
