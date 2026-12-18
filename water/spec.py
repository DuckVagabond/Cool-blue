FEATURES = dict(trans=True)
THEME = dict(bad=("#1a3a6a", "#0a1430"), good=("#1f7a6a", "#0a3028"), pattern="grid", accent="#4ad8ff")
TITLE = ("Phone fell in water?", "Don't do this")
HUD = ("PHONE SAVED", [0.2, 0.15, 0.1, 0.05, 0.4, 0.65, 0.85, 1.0, 0.2])
MOODS = [3, 3, 0, 3, 1, 1, 2, 2, 0]
LABELS = [None, "short circuit", "rice doesn't dry it", "heat damages it", "power off first", "air dry", "repair shop", "still works", None]
RESULT = "still works"
SHOTS = [
 [("icon", "phone", 540, 690, 200, {"a": "shake"}), ("icon", "drop", 800, 620, 120, {"w": "water", "a": "float"}), ("icon", "skull", 270, 640, 100, {"w": "don't", "a": "pulse"})],
 [("icon", "phone", 400, 720, 180, {"a": "shake"}), ("icon", "drop", 720, 620, 120, {"w": "check", "a": "float"}), ("num", 540, 900, 90, 0, 100, "%d%% on", "#ff6a5a", {"w": "turning", "w0": "turning", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "check"})],
 [("icon", "phone", 400, 720, 180, {"a": "shake"}), ("icon", "bag", 720, 640, 140, {"w": "rice", "a": "float"}), ("text", "0% dried", 540, 900, 80, "#ff6a5a", {"w": "burying"}), ("mark", "cross", 880, 520, 55, {"w": "rice"})],
 [("icon", "phone", 400, 720, 180, {"a": "shake"}), ("icon", "fire", 720, 640, 140, {"w": "hair", "a": "float"}), ("num", 540, 900, 90, 25, 70, "%d°C", "#ff6a5a", {"w": "blasting", "w0": "blasting", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "dryer"})],
 [("icon", "phone", 400, 720, 180, {"a": "pulse"}), ("icon", "bulb", 720, 620, 110, {"w": "power", "a": "float"}), ("text", "power OFF", 540, 900, 80, "#7ee8a0", {"w": "power"}), ("mark", "check", 880, 520, 55, {"w": "charge"})],
 [("icon", "phone", 400, 720, 180, {"a": "pulse"}), ("icon", "clock", 720, 640, 130, {"w": "air", "a": "pulse"}), ("num", 540, 900, 90, 0, 24, "%d h dry", "#7ee8a0", {"w": "day", "w0": "wipe", "t1": 1.9}), ("mark", "check", 880, 520, 55, {"w": "day"})],
 [("icon", "phone", 400, 720, 180, {"a": "pulse"}), ("icon", "shield", 720, 640, 130, {"w": "repair", "a": "float"}), ("mark", "check", 880, 520, 55, {"w": "safe"})],
 [("icon", "phone", 400, 700, 200, {"a": "float", "w": "weeks"}), ("icon", "heart", 740, 620, 110, {"w": "works", "a": "pulse"}), ("icon", "drop", 270, 600, 80, {"w": "phone"}), ("burst", 540, 700, 280, {"w": "still"})],
 None,
]
