CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#10041e", "#2a0a2e"), good=("#04101e", "#0a2a3a"), scene="neon", accent="#ffb23a")
TITLE = ("Charging so slowly?", "Try this")
HUD = ("CHARGE SPEED", [0.1, 0.1, 0.1, 0.1, 0.4, 0.6, 0.85, 1.0, 0.1])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "cheap cable", "blocked port", "weak source", "good cable", "clean port", "strong adapter", "half the time", None]
RESULT = "half the time"
SHOTS = [
 [("icon", "phone", 540, 730, 250, {"a": "shake"}), ("num", 830, 600, 80, 1, 9, "%d%%", "#ff6a9a", {"w": "slowly", "w0": "charging", "t1": 2.0}), ("icon", "clock", 250, 620, 100, {"w": "slowly", "a": "float"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "wifi", 780, 700, 120, {"w": "cable", "a": "float"}), ("text", "cheap cable", 780, 900, 62, "#ff6a9a", {"w": "cheap"}), ("mark", "cross", 880, 520, 55, {"w": "old"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "cloud", 780, 700, 120, {"w": "lint", "a": "float"}), ("text", "lint in port", 780, 900, 62, "#ff6a9a", {"w": "stuck"}), ("mark", "cross", 880, 520, 55, {"w": "port"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "box", 780, 700, 120, {"w": "laptop", "a": "float"}), ("text", "laptop USB", 780, 900, 62, "#ff6a9a", {"w": "charging"}), ("mark", "cross", 880, 520, 55, {"w": "laptop"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "shield", 780, 700, 130, {"w": "original", "a": "pulse"}), ("text", "certified", 780, 900, 66, "#4af0ff", {"w": "certified"}), ("mark", "check", 880, 520, 55, {"w": "cable"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "spray", 780, 700, 120, {"w": "clean", "a": "float"}), ("text", "toothpick", 780, 900, 66, "#4af0ff", {"w": "wooden"}), ("mark", "check", 880, 520, 55, {"w": "toothpick"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "bulb", 780, 700, 130, {"w": "wall", "a": "pulse"}), ("text", "enough watts", 780, 900, 62, "#4af0ff", {"w": "watts"}), ("mark", "check", 880, 520, 55, {"w": "watts"})],
 [("icon", "phone", 400, 700, 230, {"a": "float", "w": "weeks"}), ("icon", "clock", 740, 640, 120, {"w": "half", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "time"}), ("burst", 540, 700, 280, {"w": "charges"})],
 None,
]
