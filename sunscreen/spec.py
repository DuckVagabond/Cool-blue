FEATURES = dict(trans=True)
THEME = dict(bad=("#6a3a1a", "#2a1408"), good=("#c8782a", "#5a3010"), pattern="rays", accent="#ffc23a")
TITLE = ("Sunscreen, still burned?", "Here's why")
HUD = ("SKIN SAFE", [0.2, 0.1, 0.1, 0.1, 0.45, 0.7, 0.9, 1.0, 0.2])
MOODS = [0, 3, 0, 3, 1, 1, 2, 2, 0]
LABELS = [None, "too little", "once is not enough", "skipped spots", "two fingers", "every 2 hours", "ears + neck + feet", "no sunburn", None]
RESULT = "no sunburn"
SHOTS = [
 [("icon", "sun", 540, 690, 200, {"a": "spin"}), ("icon", "sunscreen", 270, 760, 110, {"t": 0.6, "a": "float"}), ("text", "ouch", 820, 600, 80, "#ff6a5a", {"t": 0.9, "rot": 0.12})],
 [("icon", "sunscreen", 300, 700, 170, {"a": "float"}), ("bar", 560, 940, 520, 0.1, 0.15, "#ff5a4a", {"label": "amount", "t0": 0.5, "t1": 1.6}), ("mark", "cross", 840, 560, 55, {"t": 1.7})],
 [("icon", "clock", 300, 700, 150, {"a": "pulse"}), ("num", 760, 700, 100, 0, 6, "%d h later", "#ff6a5a", {"t0": 0.4, "t1": 1.8}), ("mark", "cross", 540, 520, 55, {"t": 1.8})],
 [("card", 540, 690, 520, 280, [("ears", "", "#e8382f"), ("neck", "", "#e8382f"), ("feet", "", "#e8382f")], {"title": "skipped"}), ("mark", "cross", 880, 500, 55, {"t": 1.8})],
 [("icon", "sunscreen", 300, 700, 160, {"a": "float"}), ("text", "2 fingers", 760, 700, 80, "#ffe080", {"t": 0.5}), ("mark", "check", 540, 520, 55, {"t": 1.6})],
 [("icon", "clock", 300, 700, 140, {"a": "pulse"}), ("num", 760, 700, 100, 0, 2, "%d h", "#7ee8a0", {"t0": 0.4, "t1": 1.6}), ("icon", "drop", 540, 540, 70, {"t": 0.8}), ("mark", "check", 880, 520, 55, {"t": 1.8})],
 [("card", 540, 690, 520, 280, [("ears", "", "#2fcf6a"), ("neck", "", "#2fcf6a"), ("feet", "", "#2fcf6a")], {"title": "covered"}), ("mark", "check", 880, 500, 55, {"t": 1.8})],
 [("icon", "shield", 540, 690, 190, {"a": "pulse"}), ("icon", "sun", 270, 600, 100, {"a": "spin", "t": 0.5}), ("burst", 540, 700, 280, {"t": 0.6})],
 None,
]

SYNC = [
  [None, 'sunscreen', 'burned'],
  [None, 'far', 'little'],
  [None, 'once', 'forgetting'],
  [None, 'feet'],
  [None, 'two', 'neck'],
  [None, 'two', 'swimming', 'swimming'],
  [None, 'feet'],
  [None, 'painful', 'sunburns'],
  None]
