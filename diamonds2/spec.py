CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#3a5a8a", "#1a2a4a"), good=("#6a4a2e", "#3a2418"), scene="mine", accent="#6ae8ff")
TITLE = ("Can't find diamonds?", "Best level at the end")
HUD = ("DIAMONDS", [0.05, 0.05, 0.05, 0.05, 0.35, 0.55, 0.75, 1.0, 0.05])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "too shallow", "no plan", "lava = danger", "go deep", "long tunnel", "water bucket", "best level", None]
RESULT = "Y -59"
SHOTS = [
 [("icon", "diamond", 540, 700, 230, {"a": "shake"}), ("text", "Y level at the end!", 540, 940, 62, "#ffe680", {"w": "best", "a": "pulse"}), ("icon", "pick", 850, 600, 110, {"w": "diamonds", "a": "float"})],
 [("icon", "pick", 400, 720, 200, {"a": "shake"}), ("num", 760, 720, 90, 70, 64, "Y %d", "#ff6a5a", {"w": "surface", "w0": "mining", "t1": 1.6}), ("text", "0 diamonds", 760, 900, 70, "#ff6a5a", {"w": "near"}), ("mark", "cross", 880, 520, 55, {"w": "surface"})],
 [("icon", "pick", 400, 720, 200, {"a": "shake"}), ("arrow", 760, 600, 760, 860, "#ff6a5a", {"w": "straight"}), ("text", "no plan", 760, 930, 70, "#ff6a5a", {"w": "straight"}), ("mark", "cross", 880, 520, 55, {"w": "down"})],
 [("icon", "fire", 400, 720, 200, {"a": "shake"}), ("icon", "drop", 760, 700, 120, {"w": "water", "a": "float"}), ("mark", "cross", 760, 700, 90, {"w": "bucket"}), ("text", "lava!", 760, 900, 80, "#ff6a5a", {"w": "bucket"})],
 [("icon", "pick", 400, 720, 200, {"a": "pulse"}), ("arrow", 760, 580, 760, 850, "#4ad8a0", {"w": "go"}), ("num", 760, 930, 80, 64, -40, "Y %d", "#7ee8a0", {"w": "deeper", "w0": "deep", "t1": 1.8}), ("mark", "check", 880, 520, 55, {"w": "deep"})],
 [("icon", "pick", 400, 720, 200, {"a": "pulse"}), ("arrow", 540, 840, 900, 840, "#4ad8a0", {"w": "long"}), ("icon", "eye", 760, 660, 110, {"w": "tunnel", "a": "pulse"}), ("mark", "check", 880, 520, 55, {"w": "tunnel"})],
 [("icon", "drop", 400, 720, 180, {"a": "float"}), ("icon", "fire", 760, 700, 120, {"w": "lava", "a": "float"}), ("mark", "check", 880, 520, 55, {"w": "lava"})],
 [("text", "Y -59", 540, 720, 200, "#7ee8ff", {"w": "fifty", "a": "pulse"}), ("icon", "diamond", 250, 600, 130, {"w": "diamonds", "a": "float"}), ("icon", "diamond", 830, 600, 130, {"w": "best", "a": "float"}), ("burst", 540, 700, 300, {"w": "fifty"})],
 None,
]
