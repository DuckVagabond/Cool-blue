NO_MASCOT = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#3a2a5a", "#120a28"), good=("#1a6a5a", "#082a28"), pattern="rays", accent="#ffd23f")
TITLE = ("Phone charging slow?", "Here's why")
HUD = ("CHARGE SPEED", [0.15, 0.1, 0.1, 0.1, 0.45, 0.65, 0.85, 1.0, 0.15])
MOODS = [0] * 9
LABELS = [None, "frayed = slow", "blocked port", "weak power", "original cable", "clean port", "wall adapter", "2x faster", None]
RESULT = "2x faster"
SHOTS = [
 [("icon", "phone", 540, 690, 210, {"a": "shake"}), ("icon", "clock", 800, 620, 110, {"w": "slow", "a": "pulse"}), ("icon", "skull", 270, 640, 90, {"w": "painfully", "a": "float"})],
 [("icon", "phone", 330, 700, 170, {"a": "shake"}), ("bar", 700, 760, 340, 0.6, 0.1, "#ff5a4a", {"label": "speed", "w": "cheap", "w0": "frayed", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "frayed"})],
 [("icon", "phone", 330, 700, 170, {"a": "shake"}), ("icon", "cloud", 700, 640, 140, {"w": "lint", "a": "float"}), ("text", "blocked", 540, 900, 80, "#ff6a5a", {"w": "stuck"}), ("mark", "cross", 880, 520, 55, {"w": "port"})],
 [("icon", "phone", 330, 700, 170, {"a": "shake"}), ("icon", "box", 700, 640, 140, {"w": "computer's", "a": "float"}), ("num", 540, 900, 90, 5, 1, "%d W", "#ff6a5a", {"w": "computer's", "w0": "charging", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "usb"})],
 [("icon", "phone", 330, 700, 170, {"a": "pulse"}), ("bar", 700, 760, 340, 0.1, 0.9, "#4ad8a0", {"label": "speed", "w": "original", "w0": "original", "t1": 1.8}), ("mark", "check", 880, 520, 55, {"w": "certified"})],
 [("icon", "phone", 330, 700, 170, {"a": "pulse"}), ("icon", "star", 700, 640, 120, {"w": "clean", "a": "spin"}), ("text", "port clean", 540, 900, 80, "#7ee8a0", {"w": "toothpick"}), ("mark", "check", 880, 520, 55, {"w": "gently"})],
 [("icon", "phone", 330, 700, 170, {"a": "pulse"}), ("icon", "shield", 700, 640, 130, {"w": "wall", "a": "float"}), ("num", 540, 900, 90, 5, 20, "%d W", "#7ee8a0", {"w": "wall", "w0": "plug", "t1": 1.8}), ("mark", "check", 880, 520, 55, {"w": "adapter"})],
 [("icon", "phone", 400, 700, 200, {"a": "float", "w": "weeks"}), ("icon", "clock", 740, 620, 120, {"w": "half", "a": "pulse"}), ("icon", "heart", 270, 600, 80, {"w": "time"}), ("burst", 540, 700, 280, {"w": "charges"})],
 None,
]
