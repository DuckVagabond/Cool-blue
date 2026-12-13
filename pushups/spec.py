FEATURES = dict(trans=True)
THEME = dict(bad=("#3a2a2a", "#140c0c"), good=("#8a3a2a", "#3a1410"), pattern="stripes", accent="#ff8a5a")
TITLE = ("Push ups too hard?", "Check your form")
HUD = ("FORM", [0.15, 0.1, 0.1, 0.1, 0.45, 0.7, 0.9, 1.0, 0.15])
MOODS = [0, 3, 0, 3, 1, 1, 2, 2, 0]
LABELS = [None, "elbows flared", "hips sagging", "half reps", "45 degrees", "straight line", "full range", "twice the reps", None]
RESULT = "2x the reps"
SHOTS = [
 [("icon", "dumbbell", 540, 700, 200, {"a": "shake"}), ("text", "ugh...", 820, 580, 70, "#ffb08a", {"t": 0.8, "rot": 0.1})],
 [("ring", 540, 700, 150, 0.0, 0.5, "#ff5a4a", {"label": "%d°", "scale": 180, "t0": 0.4, "t1": 1.6}), ("mark", "cross", 860, 520, 55, {"t": 1.7})],
 [("chart", 540, 690, 640, 300, [0.9, 0.85, 0.7, 0.5, 0.3, 0.15], "#ff5a4a", {"t0": 0.4, "t1": 1.8}), ("text", "sag", 840, 520, 60, "#ffb08a", {"t": 1.2}), ("mark", "cross", 220, 520, 55, {"t": 1.8})],
 [("bar", 540, 700, 600, 0.0, 0.5, "#ff5a4a", {"label": "range of motion", "t0": 0.4, "t1": 1.6}), ("mark", "cross", 860, 540, 55, {"t": 1.7})],
 [("ring", 540, 700, 150, 0.5, 0.25, "#4ad8a0", {"label": "%d°", "scale": 180, "t0": 0.4, "t1": 1.6}), ("mark", "check", 860, 520, 55, {"t": 1.7})],
 [("icon", "shield", 540, 690, 180, {"a": "pulse"}), ("text", "core tight", 540, 900, 70, "#ffc0a0", {"t": 0.8}), ("mark", "check", 860, 520, 55, {"t": 1.7})],
 [("bar", 540, 700, 600, 0.5, 0.95, "#4ad8a0", {"label": "range of motion", "t0": 0.4, "t1": 1.6}), ("mark", "check", 860, 540, 55, {"t": 1.7})],
 [("icon", "trophy", 540, 680, 190, {"a": "pulse"}), ("num", 540, 900, 90, 5, 10, "%d reps", "#ffd23f", {"t0": 0.4, "t1": 1.6}), ("burst", 540, 700, 280, {"t": 0.6})],
 None,
]

SYNC = [
  [None, 'hard'],
  [None, 'wide'],
  [None, 'sagging', 'floor'],
  [None, 'down'],
  [None, 'degrees'],
  [None, 'core', 'line'],
  [None, 'touches'],
  [None, 'twice', 'many'],
  None]
