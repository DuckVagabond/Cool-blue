FEATURES = dict(trans=True)
THEME = dict(bad=("#3a5a78", "#142636"), good=("#4aa0d8", "#12486a"), pattern="rays", accent="#8fe0ff")
TITLE = ("Streaky windows?", "It's not the cleaner")
HUD = ("CLARITY", [0.2, 0.15, 0.1, 0.1, 0.5, 0.7, 0.85, 1.0, 0.2])
MOODS = [0, 3, 0, 3, 1, 1, 2, 2, 0]
LABELS = [None, "sun dries it too fast", "paper = lint", "too wet = streaks", "cloudy day", "microfiber + squeegee", "vinegar + water", "crystal clear", None]
RESULT = "crystal clear"
SHOTS = [
 [("wipe", 540, 690, 200, 0.9, 0.9, {"a": "pulse"}), ("text", "streaks", 800, 560, 70, "#d8c8a8", {"w": "streaky", "rot": 0.1})],
 [("icon", "sun", 290, 640, 140, {"a": "spin"}), ("wipe", 740, 700, 190, 0.5, 0.9, {"w": "cleaning", "w0": "cleaning", "t1": 2.0}), ("mark", "cross", 540, 520, 55, {"w": "sunlight"})],
 [("icon", "box", 290, 700, 130, {"a": "float"}), ("text", "paper towel", 290, 860, 40, "#ffe0b0", {"w": "towels"}), ("wipe", 740, 700, 190, 0.5, 0.85, {"w": "wiping", "w0": "wiping", "t1": 2.0}), ("mark", "cross", 540, 520, 55, {"w": "towels"})],
 [("icon", "spray", 290, 700, 170, {"a": "shake"}), ("num", 760, 640, 90, 1, 9, "%d sprays", "#ff6a5a", {"w": "way", "w0": "way", "t1": 2.0}), ("stack", "drop", 640, 780, 55, 4, 60, 0, {"w": "much"}), ("mark", "cross", 540, 520, 55, {"w": "much"})],
 [("icon", "cloud", 290, 650, 160, {"a": "float"}), ("wipe", 740, 700, 190, 0.9, 0.9, {"w": "shade"}), ("mark", "check", 540, 520, 55, {"w": "shade"})],
 [("icon", "tshirt", 290, 700, 140, {"a": "float"}), ("wipe", 740, 700, 190, 0.9, 0.0, {"w": "cloth", "w0": "squeegee", "t1": 2.2}), ("mark", "check", 540, 520, 55, {"w": "squeegee"})],
 [("icon", "drop", 270, 700, 130, {"a": "pulse"}), ("text", "+", 430, 700, 90, "#ffffff", {"w": "and"}), ("icon", "spray", 600, 700, 140, {"w": "water", "a": "float"}), ("text", "= enough", 840, 700, 54, "#9ef0c8", {"w": "enough"}), ("mark", "check", 540, 520, 55, {"w": "enough"})],
 [("wipe", 540, 690, 220, 0.0, 0.0, {"a": "pulse", "w": "glass"}), ("icon", "sun", 860, 540, 100, {"a": "spin", "w": "perfectly"}), ("burst", 540, 700, 280, {"w": "clear"})],
 None,
]
