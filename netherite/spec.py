CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#2a0606", "#5a1010"), good=("#1a0a2a", "#4a1a3a"), scene="neon", accent="#ff8a3a")
TITLE = ("No netherite?", "Best level at the end")
HUD = ("NETHERITE", [0.05, 0.05, 0.05, 0.05, 0.35, 0.55, 0.75, 1.0, 0.05])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "wrong spot", "no plan", "no protection", "Y 15", "long tunnel", "fire safe", "best level", None]
RESULT = "Y 15"
SHOTS = [
 [("icon", "pick", 540, 700, 230, {"a": "shake"}), ("text", "Best level at the end!", 540, 940, 58, "#ffb060", {"w": "level", "a": "pulse"}), ("icon", "fire", 850, 600, 100, {"w": "netherite", "a": "float"})],
 [("icon", "pick", 400, 720, 200, {"a": "shake"}), ("num", 760, 720, 90, 120, 128, "Y %d", "#ff6a5a", {"w": "roof", "w0": "searching", "t1": 1.6}), ("text", "0 debris", 760, 900, 70, "#ff6a5a", {"w": "nether"}), ("mark", "cross", 880, 520, 55, {"w": "roof"})],
 [("icon", "pick", 400, 720, 200, {"a": "shake"}), ("arrow", 760, 600, 760, 860, "#ff6a5a", {"w": "digging"}), ("text", "no plan", 760, 930, 70, "#ff6a5a", {"w": "plan"}), ("mark", "cross", 880, 520, 55, {"w": "plan"})],
 [("icon", "fire", 400, 720, 200, {"a": "shake"}), ("icon", "skull", 760, 700, 120, {"w": "fire", "a": "float"}), ("text", "burned!", 760, 900, 80, "#ff6a5a", {"w": "potion"}), ("mark", "cross", 880, 520, 55, {"w": "potion"})],
 [("icon", "pick", 400, 720, 200, {"a": "pulse"}), ("arrow", 760, 580, 760, 850, "#4ad8a0", {"w": "go"}), ("num", 760, 930, 80, 128, 15, "Y %d", "#7ee8a0", {"w": "fifteen", "w0": "go", "t1": 1.8}), ("mark", "check", 880, 520, 55, {"w": "fifteen"})],
 [("icon", "pick", 400, 720, 200, {"a": "pulse"}), ("arrow", 540, 840, 900, 840, "#4ad8a0", {"w": "long"}), ("icon", "eye", 760, 660, 110, {"w": "tunnel", "a": "pulse"}), ("mark", "check", 880, 520, 55, {"w": "tunnel"})],
 [("icon", "drop", 400, 720, 180, {"a": "float"}), ("icon", "shield", 760, 700, 120, {"w": "fire", "a": "pulse"}), ("mark", "check", 880, 520, 55, {"w": "bucket"})],
 [("text", "Y 15", 540, 720, 220, "#ffb060", {"w": "fifteen", "a": "pulse"}), ("icon", "fire", 250, 600, 120, {"w": "best", "a": "float"}), ("icon", "trophy", 830, 600, 130, {"w": "level", "a": "float"}), ("burst", 540, 700, 300, {"w": "fifteen"})],
 None,
]
