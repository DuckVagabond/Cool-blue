from common import *
TX0, TX1, TY0, TY1 = 150, 930, 660, 1150
def room(ctx, night):
    ctx.set_source_rgba(*hexc("#cfe3d5")); ctx.rectangle(0, 0, W, 1250); ctx.fill()
    ctx.set_source_rgba(*hexc("#a8c4cf")); ctx.rectangle(0, 1250, W, H); ctx.fill()
    # picture frame
    ctx.new_path(); ctx.rectangle(120, 210, 220, 190); fs(ctx, hexc("#24457a"), 7)
    ctx.save(); ctx.rectangle(120, 210, 220, 190); ctx.clip()
    ctx.new_path(); ctx.arc(270, 275, 30, 0, 6.3); ctx.set_source_rgba(*hexc("#ffd23f")); ctx.fill()
    ctx.new_path(); ctx.move_to(110, 410); ctx.line_to(190, 300); ctx.line_to(250, 370); ctx.line_to(290, 330); ctx.line_to(350, 410); ctx.close_path(); fs(ctx, hexc("#f08a24"), 4)
    ctx.restore(); ctx.new_path(); ctx.rectangle(120, 210, 220, 190); ctx.set_line_width(7); ctx.set_source_rgba(*INK); ctx.stroke()
    # window
    wx, wy, ww, wh = 690, 250, 330, 360
    ctx.new_path(); ctx.rectangle(wx - 14, wy - 14, ww + 28, wh + 28); fs(ctx, hexc("#f6f4ee"), 6)
    ctx.new_path(); ctx.rectangle(wx, wy, ww, wh); fs(ctx, hexc("#26386b") if night else hexc("#bfe4f3"), 5)
    ctx.save(); ctx.rectangle(wx, wy, ww, wh); ctx.clip()
    ctx.new_path(); ell(ctx, wx + 170, wy + wh + 60, 300, 150); fs(ctx, hexc("#3e5a3c") if night else hexc("#8cc76b"), 5)
    ctx.new_path(); ctx.rectangle(wx + 80, wy + 170, 20, 120); fs(ctx, hexc("#5b3e28"), 4)
    for (cx, cy, r) in ((wx + 90, wy + 150, 62), (wx + 50, wy + 190, 45), (wx + 135, wy + 185, 48)):
        ctx.new_path(); ctx.arc(cx, cy, r, 0, 2 * math.pi); fs(ctx, hexc("#2f5a35") if night else hexc("#4f9a4a"), 4)
    if night:
        ctx.new_path(); ctx.arc(wx + 250, wy + 90, 38, 0, 2 * math.pi); fs(ctx, hexc("#fff3b8"), 4)
        ctx.new_path(); ctx.arc(wx + 268, wy + 78, 34, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#26386b")); ctx.fill()
    ctx.restore()
    ctx.new_path(); ctx.move_to(wx + ww / 2, wy); ctx.line_to(wx + ww / 2, wy + wh); ctx.move_to(wx, wy + wh / 2); ctx.line_to(wx + ww, wy + wh / 2)
    ctx.set_line_width(12); ctx.set_source_rgba(*hexc("#f6f4ee")); ctx.stroke_preserve(); ctx.set_line_width(3); ctx.set_source_rgba(*INK); ctx.stroke()
    ctx.new_path(); ctx.rectangle(wx - 30, wy + wh + 14, ww + 60, 24); fs(ctx, hexc("#f6f4ee"), 5)
    # cabinet
    ctx.new_path(); ctx.rectangle(55, 1150, 970, 40); fs(ctx, hexc("#c98f55"), 6)
    ctx.new_path(); ctx.rectangle(70, 1190, 940, 520); fs(ctx, hexc("#ddb07a"), 6)
    for i in range(3):
        ctx.new_path(); ctx.rectangle(95 + i * 305, 1220, 280, 450); fs(ctx, hexc("#e4bb89"), 4)
        ctx.new_path(); ctx.arc(95 + i * 305 + (250 if i < 2 else 30), 1445, 9, 0, 2 * math.pi); fs(ctx, hexc("#8a5a33"), 3)
    ctx.set_source_rgba(0, 0, 0, 0.12); ctx.rectangle(70, 1710, 940, 26); ctx.fill()
    # plant
    ctx.new_path(); ctx.move_to(62, 1150); ctx.line_to(72, 1080); ctx.line_to(128, 1080); ctx.line_to(138, 1150); ctx.close_path(); fs(ctx, hexc("#c4643c"), 5)
    for a in (-0.9, -0.4, 0.05, 0.5, 0.95):
        ctx.new_path(); ctx.move_to(100, 1082)
        ex, ey = 100 + 120 * math.sin(a), 1082 - 120 * math.cos(a)
        ctx.curve_to(100 + 20 * math.sin(a), 1050, ex - 10, ey + 30, ex, ey)
        ctx.curve_to(ex + 25, ey + 40, 115, 1050, 100, 1082); fs(ctx, hexc("#5aa350"), 4)
