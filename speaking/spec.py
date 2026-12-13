FEATURES = dict(trans=True)
THEME = dict(bad=("#4a2040", "#1c0a1a"), good=("#7a3a78", "#2a1028"), pattern="rays", accent="#ff9ae8")
TITLE = ("Shaky voice?", "It's fixable")
HUD = ("CONFIDENCE", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [0, 3, 0, 3, 1, 1, 2, 2, 0]
LABELS = [None, "too fast", "um... um...", "eyes on paper", "slow + breathe", "pause = power", "3 key points", "they listen", None]
RESULT = "they listen"
SHOTS = [
 [("icon", "mic", 330, 700, 170, {"a": "shake"}), ("wave", 740, 700, 380, 200, 3.0, 0.9, "#ff6a8a", {"t": 0.4})],
 [("wave", 540, 690, 700, 260, 4.5, 0.9, "#ff6a8a", {"t": 0.3}), ("icon", "mic", 540, 520, 80, {}), ("mark", "cross", 870, 520, 55, {"t": 1.7})],
 [("speech", "um...", 330, 620, 300, {"fs": 56}), ("speech", "uh...", 760, 700, 300, {"t": 0.7, "fs": 56, "col": "#ffe0e0"}), ("speech", "um...", 440, 830, 300, {"t": 1.3, "fs": 56}), ("mark", "cross", 880, 520, 55, {"t": 1.9})],
 [("icon", "slide", 540, 700, 200, {"a": "float"}), ("text", "notes", 540, 520, 70, "#ffc0d0", {"t": 0.4}), ("mark", "cross", 840, 520, 55, {"t": 1.6})],
 [("icon", "cloud", 300, 700, 140, {"a": "float"}), ("ring", 740, 700, 130, 0, 1, "#ff9ae8", {"label": "breathe", "t0": 0.4, "t1": 1.8}), ("mark", "check", 540, 520, 55, {"t": 1.7})],
 [("wave", 540, 690, 700, 240, 2.0, 0.9, "#ff9ae8", {"t": 0.3}), ("text", "pause", 540, 870, 80, "#ffd0f2", {"t": 1.2}), ("mark", "check", 860, 520, 55, {"t": 1.9})],
 [("icon", "star", 260, 700, 120, {"a": "pulse"}), ("icon", "star", 540, 700, 120, {"a": "pulse", "t": 0.6}), ("icon", "star", 820, 700, 120, {"a": "pulse", "t": 0.9}), ("mark", "check", 540, 520, 55, {"t": 1.7})],
 [("icon", "mic", 330, 700, 170, {"a": "float"}), ("icon", "heart", 740, 660, 100, {"a": "pulse", "t": 0.6}), ("burst", 540, 700, 280, {"t": 0.6})],
 None,
]

SYNC = [[None, 'shakes'],
  [None, 'way', 'fast'],
  [None, 'pause', 'um', 'um'],
  [None, 'reading', 'notes'],
  [None, 'breathe', 'start'],
  [None, 'pause', 'confident'],
  [None, 'key', 'points', 'room'],
  [None, 'people', 'listen'],
  None]
