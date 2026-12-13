FEATURES = dict(trans=True)
THEME = dict(bad=("#2a3a58", "#10182a"), good=("#2a7aa8", "#0e3a58"), pattern="waves", accent="#7fd8ff")
TITLE = ("Smelly clothes?", "Even after washing")
HUD = ("FRESHNESS", [0.25, 0.2, 0.15, 0.1, 0.5, 0.7, 0.85, 1.0, 0.25])
MOODS = [0, 3, 0, 3, 1, 1, 2, 2, 0]
LABELS = [None, "overloaded", "too much soap", "damp = smell", "three quarters", "follow the label", "out + dry fast", "smells fresh", None]
RESULT = "smells fresh"
SHOTS = [
 [("icon", "wash", 540, 690, 190, {"a": "shake"}), ("icon", "tshirt", 280, 760, 110, {"t": 0.6, "a": "float"}), ("text", "ew!", 800, 640, 90, "#b8b86a", {"t": 0.9, "rot": 0.12})],
 [("icon", "wash", 540, 660, 180, {}), ("bar", 540, 900, 620, 0.7, 1.0, "#ff5a4a", {"label": "load", "t0": 0.5, "t1": 1.6}), ("mark", "cross", 850, 520, 60, {"t": 1.6})],
 [("icon", "drop", 330, 700, 160, {"a": "pulse"}), ("num", 760, 700, 110, 1, 5, "%dx", "#ff6a5a", {"t0": 0.4, "t1": 1.6}), ("stack", "cloud", 330, 520, 80, 3, 130, 0, {"t": 0.9}), ("mark", "cross", 860, 520, 60, {"t": 1.7})],
 [("icon", "wash", 300, 710, 170, {}), ("icon", "tshirt", 760, 700, 150, {"t": 0.5, "a": "float"}), ("num", 540, 900, 90, 0, 12, "%d h wet", "#ff6a5a", {"t0": 0.5, "t1": 1.8}), ("mark", "cross", 540, 530, 60, {"t": 1.7})],
 [("icon", "wash", 540, 660, 180, {}), ("bar", 540, 900, 620, 1.0, 0.75, "#4ad8a0", {"label": "load", "t0": 0.5, "t1": 1.6}), ("mark", "check", 850, 520, 60, {"t": 1.6})],
 [("icon", "drop", 300, 700, 150, {"a": "pulse"}), ("text", "1 cap", 760, 700, 110, "#7ee8a0", {"t": 0.5}), ("mark", "check", 540, 540, 60, {"t": 1.5})],
 [("icon", "tshirt", 300, 700, 170, {"a": "float"}), ("icon", "sun", 780, 660, 150, {"a": "spin", "t": 0.5}), ("mark", "check", 540, 540, 60, {"t": 1.6})],
 [("icon", "tshirt", 540, 700, 210, {"a": "pulse"}), ("icon", "heart", 810, 590, 80, {"a": "pulse", "t": 0.7}), ("burst", 540, 700, 260, {"t": 0.6})],
 None,
]

SYNC = [[None, 'clothes', 'smell'],
  [None, 'packing', 'full'],
  [None, 'way', 'soap', 'soap'],
  [None, 'wet', 'clothes', 'inside'],
  [None, 'three', 'full'],
  [None, 'label', 'more'],
  [None, 'dry', 'dry'],
  [None, 'smells', 'fresh'],
  None]
