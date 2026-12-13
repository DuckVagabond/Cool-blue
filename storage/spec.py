FEATURES = dict(trans=True)
THEME = dict(bad=("#34205a", "#120a28"), good=("#4a3a9a", "#1a1250"), pattern="stripes", accent="#b48aff")
TITLE = ("Storage full?", "Not your photos")
HUD = ("FREE SPACE", [0.05, 0.05, 0.05, 0.05, 0.3, 0.6, 0.8, 1.0, 0.05])
MOODS = [0, 3, 0, 3, 1, 1, 2, 2, 0]
LABELS = [None, "hidden cache", "saved videos", "unused apps", "clear the cache", "cloud backup", "delete unused", "30 GB free", None]
RESULT = "30 GB free"
PH = lambda rows, t=0.3: ("phone", 540, 740, 0.9, rows, {"t": t})
SHOTS = [
 [PH([("Storage full", "#e8382f"), ("Photos", "#2a86d1"), ("Apps", "#e8682f"), ("Videos", "#b04af0")])],
 [("icon", "box", 540, 660, 180, {"a": "shake"}), ("num", 540, 900, 90, 0, 8, "%d GB cache", "#ff6a5a", {"t0": 0.5, "t1": 1.8}), ("mark", "cross", 850, 520, 60, {"t": 1.7})],
 [("icon", "phone", 300, 700, 170, {"a": "float"}), ("num", 760, 700, 90, 0, 2000, "%d videos", "#ff6a5a", {"t0": 0.4, "t1": 1.8}), ("mark", "cross", 540, 540, 60, {"t": 1.7})],
 [("stack", "box", 200, 680, 90, 4, 227, 0, {"t": 0.3}), ("icon", "clock", 540, 900, 80, {"a": "pulse", "t": 1.0}), ("text", "6 months", 760, 900, 56, "#ff9a8a", {"t": 1.1}), ("mark", "cross", 540, 520, 60, {"t": 1.7})],
 [("icon", "box", 540, 650, 170, {}), ("bar", 540, 900, 600, 0.9, 0.05, "#4ad8a0", {"label": "cache", "t0": 0.5, "t1": 1.6}), ("mark", "check", 850, 520, 60, {"t": 1.6})],
 [("icon", "phone", 260, 720, 170, {}), ("arrow", 380, 700, 640, 700, "#b48aff", {"t": 0.6}), ("icon", "cloud", 800, 700, 190, {"t": 0.5, "a": "float"}), ("mark", "check", 540, 520, 60, {"t": 1.6})],
 [("stack", "box", 200, 680, 90, 4, 227, 0, {"t": 0.3}), ("mark", "cross", 200, 560, 40, {"t": 1.0}), ("mark", "cross", 427, 560, 40, {"t": 1.3}), ("mark", "cross", 654, 560, 40, {"t": 1.6}), ("mark", "cross", 881, 560, 40, {"t": 1.9}), ("bar", 540, 900, 600, 0.1, 0.8, "#4ad8a0", {"label": "free space", "t0": 0.8, "t1": 2.0})],
 [PH([("30 GB free", "#2fcf6a"), ("Photos", "#2a86d1"), ("Apps", "#e8682f"), ("Videos", "#b04af0")]), ("icon", "heart", 880, 520, 80, {"a": "pulse", "t": 0.7}), ("burst", 540, 700, 260, {"t": 0.6})],
 None,
]

SYNC = [[None],
  [None, 'app', 'cache'],
  [None, 'video', 'saved'],
  [None, 'opened', 'months', 'months'],
  [None, 'cache', 'apps'],
  [None, 'photos', 'cloud', 'delete'],
  [None, 'delete', 'apps', 'do', 'use', 'delete'],
  [None, 'thirty', 'free'],
  None]
