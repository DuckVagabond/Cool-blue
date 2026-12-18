CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#141638", "#0a0a1e"), good=("#7a5a4a", "#3a2a30"), scene="bedroom", accent="#ffb36a")
TITLE = ("Always tired in the morning?", "Stop hitting snooze")
HUD = ("ENERGY", [0.15, 0.1, 0.1, 0.1, 0.4, 0.6, 0.85, 1.0, 0.15])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "fragmented sleep", "instant stress", "body stays asleep", "one alarm", "water first", "daylight", "wide awake", None]
RESULT = "wide awake"
SHOTS = [
 [("icon", "clock", 540, 720, 230, {"a": "shake"}), ("icon", "zzz", 850, 600, 110, {"w": "snooze", "a": "float"}), ("icon", "skull", 250, 620, 90, {"w": "tired", "a": "pulse"})],
 [("icon", "clock", 400, 740, 200, {"a": "shake"}), ("num", 810, 740, 90, 0, 6, "%dx snooze", "#ff6a5a", {"w": "again", "w0": "snooze", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "again"})],
 [("icon", "phone", 400, 740, 200, {"a": "shake"}), ("icon", "inbox", 760, 700, 120, {"w": "phone", "a": "float"}), ("text", "stress first", 760, 900, 70, "#ff6a5a", {"w": "first"}), ("mark", "cross", 880, 520, 55, {"w": "thing"})],
 [("icon", "moon", 400, 740, 200, {"a": "float"}), ("text", "dark room", 760, 740, 80, "#ff6a5a", {"w": "dark"}), ("mark", "cross", 880, 520, 55, {"w": "room"})],
 [("icon", "clock", 400, 740, 200, {"a": "pulse"}), ("arrow", 540, 880, 900, 880, "#4ad8a0", {"w": "across"}), ("text", "1 alarm", 820, 700, 70, "#7ee8a0", {"w": "one"}), ("mark", "check", 880, 520, 55, {"w": "room"})],
 [("icon", "drop", 400, 740, 200, {"a": "float"}), ("icon", "cup", 760, 700, 150, {"w": "glass", "a": "float"}), ("mark", "check", 880, 520, 55, {"w": "scrolling"})],
 [("icon", "sun", 400, 740, 220, {"a": "spin"}), ("icon", "window", 760, 700, 150, {"w": "curtains", "a": "float"}), ("mark", "check", 880, 520, 55, {"w": "daylight"})],
 [("icon", "sun", 400, 700, 220, {"a": "spin", "w": "weeks"}), ("icon", "heart", 740, 640, 120, {"w": "awake", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "wake"}), ("burst", 540, 700, 280, {"w": "awake"})],
 None,
]
