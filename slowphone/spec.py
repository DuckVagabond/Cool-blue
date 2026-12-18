CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#10041e", "#2a0a2e"), good=("#04101e", "#0a2a3a"), scene="neon", accent="#ffb23a")
TITLE = ("Phone getting slower?", "Do this")
HUD = ("SPEED", [0.15, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.15])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "memory clogged", "old software", "no free space", "weekly restart", "latest version", "free space", "feels brand new", None]
RESULT = "feels brand new"
SHOTS = [
 [("icon", "phone", 540, 730, 250, {"a": "shake"}), ("icon", "clock", 850, 590, 120, {"w": "slower", "a": "pulse"}), ("icon", "skull", 250, 620, 90, {"w": "month", "a": "float"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("num", 780, 740, 90, 1, 90, "%d days up", "#ff6a9a", {"w": "never", "w0": "never", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "restarting"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "inbox", 760, 700, 120, {"w": "updates", "a": "float"}), ("text", "old version", 760, 900, 66, "#ff6a9a", {"w": "skipping"}), ("mark", "cross", 880, 520, 55, {"w": "updates"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("bar", 760, 760, 300, 0.5, 0.98, "#ff4a8a", {"label": "storage", "w": "nearly", "w0": "nearly", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "storage"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "clock", 760, 700, 120, {"w": "week", "a": "pulse"}), ("text", "1x a week", 760, 900, 70, "#4af0ff", {"w": "once"}), ("mark", "check", 880, 520, 55, {"w": "week"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "shield", 760, 700, 130, {"w": "updates", "a": "float"}), ("text", "up to date", 760, 900, 66, "#4af0ff", {"w": "fix"}), ("mark", "check", 880, 520, 55, {"w": "slowdowns"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("bar", 760, 760, 300, 0.98, 0.7, "#4af0ff", {"label": "storage", "w": "delete", "w0": "delete", "t1": 1.8}), ("mark", "check", 880, 520, 55, {"w": "free"})],
 [("icon", "phone", 400, 700, 230, {"a": "float", "w": "weeks"}), ("icon", "heart", 740, 640, 120, {"w": "brand", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "new"}), ("burst", 540, 700, 280, {"w": "feels"})],
 None,
]
