FEATURES = dict(trans=True)
THEME = dict(bad=("#1a3a3a", "#08181a"), good=("#1f7a5a", "#0a3a2c"), pattern="grid", accent="#ffd23f")
TITLE = ("Never get a raise?", "You ask wrong")
HUD = ("NEGOTIATION", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [0, 3, 0, 3, 1, 1, 2, 2, 0]
LABELS = [None, "first offer = lowball", "no proof", "silence is scary", "aim higher", "bring your results", "state it, then wait", "bigger paycheck", None]
RESULT = "bigger paycheck"
SHOTS = [
 [("icon", "coin", 540, 700, 190, {"a": "float"}), ("speech", "No raise.", 800, 580, 300, {"t": 0.7, "col": "#ffe0e0"})],
 [("speech", "Yes, thanks!", 540, 620, 520, {}), ("num", 540, 850, 100, 50, 50, "$%dk", "#ff6a5a", {"t": 0.8}), ("mark", "cross", 880, 520, 55, {"t": 1.7})],
 [("speech", "I deserve more.", 540, 700, 640, {"fs": 46}), ("text", "no proof", 540, 880, 70, "#ff9a8a", {"t": 1.0}), ("mark", "cross", 880, 520, 55, {"t": 1.8})],
 [("speech", "...or maybe less?", 540, 700, 700, {"fs": 44}), ("mark", "cross", 880, 520, 55, {"t": 1.7})],
 [("chart", 540, 690, 640, 300, [0.2, 0.3, 0.4, 0.6, 0.8, 0.95], "#4ad8a0", {"t0": 0.4, "t1": 1.8}), ("mark", "check", 860, 520, 55, {"t": 1.8})],
 [("card", 540, 690, 580, 280, [("+30% sales", "", "#2fcf6a"), ("3 projects", "", "#2a86d1"), ("saved 40 h", "", "#e8682f")], {"title": "my results"}), ("mark", "check", 880, 500, 55, {"t": 1.8})],
 [("speech", "I'm asking for $60k.", 540, 640, 700, {"fs": 42}), ("wave", 540, 830, 500, 100, 0.2, 0.05, "#7ee8a0", {"t": 1.0}), ("text", "...", 540, 930, 70, "#a8f5cc", {"t": 1.3}), ("mark", "check", 880, 520, 55, {"t": 1.8})],
 [("stack", "coin", 280, 700, 100, 3, 120, 0, {"a": "float"}), ("icon", "trophy", 800, 660, 130, {"a": "pulse", "t": 0.6}), ("burst", 540, 700, 280, {"t": 0.6})],
 None,
]

SYNC = [
  [None, 'raise'],
  [None, 'number', 'number'],
  [None, 'proof', 'proof'],
  [None, 'silence'],
  [None, 'target'],
  [None, 'results'],
  [None, 'then', 'quiet', 'quiet'],
  [None, 'bigger', 'paycheck'],
  None]
