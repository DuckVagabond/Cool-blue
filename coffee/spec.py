THEME = dict(bad=("#4a2a1a", "#1e100a"), good=("#6a4528", "#2a1a0e"), pattern="dots", accent="#ffb347")
TITLE = ("Bitter coffee?", "Not the beans")
HUD = ("FLAVOR", [0.2, 0.15, 0.1, 0.1, 0.5, 0.75, 0.9, 1.0, 0.2])
MOODS = [0, 3, 0, 0, 1, 1, 2, 2, 0]
LABELS = [None, "too hot = burnt", "stale = flat", "too fine = bitter", "30 seconds", "fresh = flavor", "coarser = smooth", "smooth every morning", None]
LABEL_SIZE = 60

CUP = ("icon", "cup", 540, 700, 190, {"a": "float"})
SHOTS = [
 [CUP, ("icon", "thermo", 300, 700, 100, {"t": 0.8}), ("text", "bitter", 790, 700, 70, "#ff6a5a", {"t": 0.9, "rot": 0.1})],
 [CUP, ("icon", "thermo", 330, 640, 150, {"a": "pulse"}), ("num", 770, 640, 110, 70, 100, "%d°C", "#ff5a4a", {"t0": 0.4, "t1": 1.6}), ("icon", "fire", 540, 860, 80, {"t": 0.9, "a": "float"})],
 [("icon", "cup", 300, 700, 150, {}), ("icon", "bag", 540, 700, 150, {"t": 0.5}), ("card", 800, 700, 250, 220, [("2 weeks", "", "#e8682f"), ("old", "", "#e8382f")], {"t": 0.8, "fs": 34}), ("mark", "cross", 800, 540, 60, {"t": 1.6})],
 [("icon", "tire", 540, 700, 170, {"a": "spin", "t": 0.2}), ("bar", 540, 900, 600, 0.2, 0.95, "#e8382f", {"label": "extraction", "t0": 0.6, "t1": 1.8}), ("mark", "cross", 840, 560, 60, {"t": 1.7})],
 [CUP, ("num", 540, 520, 130, 0, 30, "%ds", "#7ee8a0", {"t0": 0.3, "t1": 1.4}), ("icon", "clock", 800, 760, 95, {"a": "pulse"}), ("mark", "check", 300, 700, 60, {"t": 1.6})],
 [("icon", "bag", 360, 700, 150, {"a": "float"}), ("icon", "leaf", 720, 700, 140, {"t": 0.6, "a": "float"}), ("burst", 540, 700, 220, {"t": 1.0}), ("mark", "check", 540, 520, 60, {"t": 1.4})],
 [("icon", "tire", 540, 700, 170, {"t": 0.2}), ("bar", 540, 900, 600, 0.95, 0.5, "#7ee8a0", {"label": "bitterness", "t0": 0.6, "t1": 1.8}), ("mark", "check", 840, 560, 60, {"t": 1.7})],
 [CUP, ("icon", "heart", 790, 640, 90, {"a": "pulse", "t": 0.7}), ("icon", "sun", 300, 640, 90, {"t": 0.5, "a": "spin"})],
 None,
]

SYNC = [[None, 'coffee', 'bitter'],
  [None, 'water', 'straight', 'boil'],
  [None, 'beans', 'weeks', 'old'],
  [None, 'too', 'fine'],
  [None, 'thirty', 'seconds', 'pour'],
  [None, 'fresh', 'grind', 'before'],
  [None, 'coarser', 'difference'],
  [None, 'smooth', 'morning'],
  None]
