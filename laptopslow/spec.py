CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#10041e", "#2a0a2e"), good=("#04101e", "#0a2a3a"), scene="neon", accent="#ffb23a")
TITLE = ("Laptop slow and loud?", "Fix it today")
HUD = ("SPEED", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "too many tabs", "never restarted", "startup overload", "close tabs", "weekly restart", "startup trimmed", "boots in seconds", None]
RESULT = "boots in seconds"
SHOTS = [
 [("icon", "laptop", 540, 730, 260, {"a": "shake"}), ("icon", "fire", 850, 600, 100, {"w": "loud", "a": "float"}), ("icon", "clock", 250, 620, 100, {"w": "slow", "a": "pulse"})],
 [("icon", "laptop", 400, 740, 220, {"a": "shake"}), ("num", 830, 740, 80, 3, 30, "%d tabs", "#ff6a9a", {"w": "thirty", "w0": "thirty", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "open"})],
 [("icon", "laptop", 400, 740, 220, {"a": "shake"}), ("num", 830, 740, 80, 1, 60, "%d days up", "#ff6a9a", {"w": "never", "w0": "never", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "restarting"})],
 [("icon", "laptop", 400, 740, 220, {"a": "shake"}), ("bar", 760, 760, 300, 0.3, 1.0, "#ff4a8a", {"label": "startup apps", "w": "startup", "w0": "many", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "apps"})],
 [("icon", "laptop", 400, 740, 220, {"a": "pulse"}), ("text", "close them", 780, 760, 66, "#4af0ff", {"w": "close"}), ("mark", "check", 880, 520, 55, {"w": "using"})],
 [("icon", "laptop", 400, 740, 220, {"a": "pulse"}), ("icon", "clock", 780, 700, 120, {"w": "week", "a": "pulse"}), ("text", "1x a week", 780, 900, 66, "#4af0ff", {"w": "once"}), ("mark", "check", 880, 520, 55, {"w": "week"})],
 [("icon", "laptop", 400, 740, 220, {"a": "pulse"}), ("bar", 760, 760, 300, 1.0, 0.3, "#4af0ff", {"label": "startup apps", "w": "off", "w0": "turn", "t1": 1.8}), ("mark", "check", 880, 520, 55, {"w": "need"})],
 [("icon", "laptop", 400, 700, 240, {"a": "float", "w": "weeks"}), ("icon", "heart", 740, 640, 120, {"w": "boots", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "seconds"}), ("burst", 540, 700, 280, {"w": "later"})],
 None,
]
