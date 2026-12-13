FEATURES = dict(trans=True)
THEME = dict(bad=("#5a4018", "#201406"), good=("#9a7a28", "#3a2c0a"), pattern="dots", accent="#ffe066")
TITLE = ("Rubbery eggs?", "It's the heat")
HUD = ("CREAMINESS", [0.1, 0.1, 0.1, 0.1, 0.5, 0.75, 0.9, 1.0, 0.1])
MOODS = [0, 3, 0, 3, 1, 1, 2, 2, 0]
LABELS = [None, "too hot", "overcooked", "not whisked", "low heat", "stop while wet", "whisk + stir", "soft + creamy", None]
RESULT = "soft + creamy"
SHOTS = [
 [("stack", "egg", 330, 700, 100, 3, 120, 0, {"a": "float"}), ("icon", "fire", 540, 880, 80, {"t": 0.7}), ("text", "rubbery", 800, 560, 70, "#ffb08a", {"t": 0.8, "rot": 0.1})],
 [("gauge", 540, 760, 230, 0.3, 1.0, "#ff5a4a", {"label": "too hot", "t0": 0.4, "t1": 1.4}), ("icon", "fire", 860, 540, 80, {"a": "float", "t": 0.5}), ("mark", "cross", 220, 520, 55, {"t": 1.7})],
 [("icon", "egg", 300, 700, 150, {"a": "float"}), ("bar", 700, 700, 380, 0.8, 0.0, "#ff5a4a", {"label": "moisture", "t0": 0.5, "t1": 1.7}), ("mark", "cross", 540, 520, 55, {"t": 1.7})],
 [("icon", "egg", 300, 700, 150, {}), ("text", "lumps", 760, 700, 90, "#ffb08a", {"t": 0.6, "rot": -0.08}), ("mark", "cross", 540, 520, 55, {"t": 1.6})],
 [("gauge", 540, 760, 230, 1.0, 0.3, "#4ad8a0", {"label": "low heat", "t0": 0.4, "t1": 1.4}), ("text", "+ butter", 860, 540, 52, "#ffe680", {"t": 1.0}), ("mark", "check", 220, 520, 55, {"t": 1.7})],
 [("icon", "egg", 300, 700, 150, {"a": "float"}), ("bar", 700, 700, 380, 0.9, 0.45, "#4ad8a0", {"label": "still wet", "t0": 0.5, "t1": 1.7}), ("mark", "check", 540, 520, 55, {"t": 1.7})],
 [("icon", "egg", 280, 700, 140, {"a": "float"}), ("wave", 730, 700, 440, 200, 1.5, 0.8, "#ffd23f", {"t": 0.5}), ("mark", "check", 540, 520, 55, {"t": 1.7})],
 [("stack", "egg", 330, 700, 100, 3, 120, 0, {"a": "pulse"}), ("icon", "heart", 800, 560, 80, {"a": "pulse", "t": 0.7}), ("burst", 540, 700, 280, {"t": 0.6})],
 None,
]

SYNC = [
  [None, 'heat', 'rubbery'],
  [None, 'hot', 'hot'],
  [None, 'until', 'dry'],
  [None, 'not', 'enough'],
  [None, 'butter', 'butter'],
  [None, 'off', 'wet'],
  [None, 'whisk', 'gently'],
  [None, 'soft', 'creamy'],
  None]
