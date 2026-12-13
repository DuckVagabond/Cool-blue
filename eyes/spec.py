FEATURES = dict(trans=True)
THEME = dict(bad=("#1a2250", "#080c24"), good=("#12506a", "#082432"), pattern="grid", accent="#5ad8ff")
TITLE = ("Tired eyes?", "Not just the screen")
HUD = ("EYE COMFORT", [0.3, 0.25, 0.2, 0.15, 0.5, 0.7, 0.85, 1.0, 0.3])
MOODS = [0, 3, 0, 3, 1, 1, 2, 2, 0]
LABELS = [None, "no blinking", "too bright", "too close", "20-20-20 rule", "match the room", "arm's length", "fresh eyes", None]
EYE = ("icon", "eye", 540, 690, 170, {"a": "pulse"})
SHOTS = [
 [EYE, ("icon", "phone", 290, 740, 100, {"t": 0.6, "a": "float"}), ("icon", "phone", 790, 740, 100, {"t": 0.8, "a": "float"})],
 [("icon", "eye", 540, 640, 170, {"a": "shake"}), ("num", 540, 880, 78, 15, 4, "%d blinks/min", "#ff6a5a", {"t0": 0.4, "t1": 1.8}), ("mark", "cross", 840, 500, 55, {"t": 1.6})],
 [("icon", "phone", 540, 690, 170, {"a": "pulse"}), ("icon", "moon", 840, 560, 100, {"t": 0.6, "a": "float"}), ("bar", 540, 900, 600, 0.3, 1.0, "#ff5a4a", {"label": "brightness", "t0": 0.5, "t1": 1.7}), ("mark", "cross", 250, 560, 55, {"t": 1.6})],
 [("icon", "eye", 250, 620, 110, {}), ("arrow", 340, 640, 560, 720, "#ff5a4a", {"t": 0.6}), ("icon", "phone", 760, 700, 190, {"t": 0.4}), ("num", 540, 900, 80, 60, 15, "%d cm", "#ff6a5a", {"t0": 0.6, "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"t": 1.7})],
 [("icon", "clock", 290, 700, 125, {"a": "pulse"}), ("num", 760, 700, 120, 0, 20, "%ds", "#7ee8f0", {"t0": 0.3, "t1": 1.6}), ("icon", "eye", 540, 520, 80, {"t": 0.6}), ("mark", "check", 540, 880, 55, {"t": 1.7})],
 [("icon", "sun", 270, 700, 120, {"a": "spin"}), ("icon", "phone", 760, 720, 160, {"t": 0.4}), ("bar", 540, 900, 600, 1.0, 0.5, "#4ad8a0", {"label": "match the room", "t0": 0.5, "t1": 1.7}), ("mark", "check", 540, 520, 55, {"t": 1.6})],
 [("icon", "eye", 250, 720, 100, {}), ("arrow", 340, 720, 700, 720, "#4ad8a0", {"t": 0.6}), ("icon", "phone", 820, 740, 115, {"t": 0.5}), ("text", "arm's length", 540, 580, 64, "#7ee8f0", {"t": 1.0}), ("mark", "check", 540, 880, 55, {"t": 1.7})],
 [("icon", "eye", 540, 690, 170, {"a": "pulse"}), ("icon", "heart", 800, 560, 80, {"a": "pulse", "t": 0.7}), ("burst", 540, 690, 260, {"t": 0.6})],
 None,
]

SYNC = [[None, 'evening', 'screen'],
  [None, 'staring', 'blinking'],
  [None, 'dark', 'bright', 'room'],
  [None, 'your', 'screen', 'close', 'close'],
  [None, 'seconds', 'look', 'seconds'],
  [None, 'screen', 'brightness', 'room'],
  [None, 'keep', 'screen', 'arm', 'away'],
  [None, 'more', 'eyes'],
  None]
