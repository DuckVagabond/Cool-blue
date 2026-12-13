FEATURES = dict(trans=True)
THEME = dict(bad=("#3a2a1a", "#160e08"), good=("#3a7a3a", "#123a14"), pattern="dots", accent="#ffb347")
TITLE = ("Overspending on food?", "It starts at home")
HUD = ("SAVINGS", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [0, 3, 0, 3, 1, 1, 2, 2, 0]
LABELS = [None, "no list = extra stuff", "hungry = impulse", "pack size tricks", "list first", "eat first", "compare per kilo", "lower bill", None]
RESULT = "lower bill"
SHOTS = [
 [("icon", "cart", 540, 690, 200, {"a": "shake"}), ("stack", "coin", 860, 560, 60, 3, 0, 70, {"t": 0.8})],
 [("icon", "cart", 300, 700, 170, {"a": "float"}), ("num", 760, 700, 100, 30, 90, "$%d", "#ff6a5a", {"t0": 0.4, "t1": 1.7}), ("mark", "cross", 540, 520, 55, {"t": 1.7})],
 [("gauge", 540, 760, 230, 0.2, 1.0, "#ff5a4a", {"label": "hungry", "t0": 0.4, "t1": 1.5}), ("icon", "apple", 860, 540, 80, {"a": "float", "t": 0.5}), ("mark", "cross", 220, 520, 55, {"t": 1.8})],
 [("card", 540, 690, 600, 260, [("Big pack", "$4.5/kg", "#e8382f"), ("Small pack", "$3/kg", "#2fcf6a")], {"title": "price per kg", "fs": 36}), ("mark", "cross", 880, 500, 55, {"t": 1.8})],
 [("card", 540, 690, 560, 320, [("milk", "", "#2a86d1"), ("eggs", "", "#e8c030"), ("rice", "", "#2fb6a0"), ("apples", "", "#e8382f")], {"title": "my list"}), ("mark", "check", 880, 500, 55, {"t": 1.8})],
 [("gauge", 540, 760, 230, 1.0, 0.1, "#4ad8a0", {"label": "full", "t0": 0.4, "t1": 1.5}), ("icon", "apple", 860, 540, 80, {"a": "float", "t": 0.5}), ("mark", "check", 220, 520, 55, {"t": 1.8})],
 [("card", 540, 690, 600, 260, [("Big pack", "$4.5/kg", "#9aa8c8"), ("Small pack", "$3/kg", "#2fcf6a")], {"title": "price per kg", "fs": 36}), ("mark", "check", 880, 500, 55, {"t": 1.8})],
 [("num", 540, 690, 170, 90, 60, "$%d", "#7ee8a0", {"t0": 0.3, "t1": 1.6}), ("icon", "cart", 840, 560, 100, {"a": "float", "t": 0.6}), ("burst", 540, 700, 280, {"t": 0.6})],
 None,
]

SYNC = [
  [None, 'overspend'],
  [None, 'without', 'list'],
  [None, 'hungry', 'hungry'],
  [None, 'kilo'],
  [None, 'have'],
  [None, 'eat', 'shopping'],
  [None, 'package'],
  [None, 'much', 'lower'],
  None]
