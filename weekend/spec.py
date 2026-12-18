CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#a8c4dc", "#e4eef4"), good=("#5ab8ff", "#d8f2ff"), scene="park", accent="#ffb23a")
TITLE = ("Weekend gone too fast?", "It's Friday, so listen")
HUD = ("WEEKEND", [0.2, 0.15, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.2])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "half the day gone", "wasted weekend", "Sunday dread", "normal wake-up", "one fun plan", "chores early", "a real weekend", None]
RESULT = "a real weekend"
SHOTS = [
 [("icon", "sun", 540, 720, 230, {"a": "spin"}), ("icon", "clock", 850, 620, 110, {"w": "fast", "a": "pulse"}), ("icon", "zzz", 250, 620, 100, {"w": "weekend", "a": "float"})],
 [("icon", "moon", 400, 740, 200, {"a": "float"}), ("num", 790, 740, 90, 8, 12, "%d:00", "#ff6a5a", {"w": "noon", "w0": "sleeping", "t1": 1.7}), ("mark", "cross", 880, 520, 55, {"w": "noon"})],
 [("icon", "phone", 400, 740, 200, {"a": "shake"}), ("text", "scroll all day", 760, 740, 60, "#ff6a5a", {"w": "plan"}), ("mark", "cross", 880, 520, 55, {"w": "all"})],
 [("stack", "box", 400, 740, 100, 3, 150, 0, {"w": "chore"}), ("text", "Sunday: 10 chores", 540, 940, 60, "#ff6a5a", {"w": "sunday"}), ("mark", "cross", 880, 520, 55, {"w": "sunday"})],
 [("icon", "clock", 400, 740, 200, {"a": "pulse"}), ("text", "+1 h max", 840, 740, 70, "#2fa85a", {"w": "hour"}), ("mark", "check", 880, 520, 55, {"w": "normal"})],
 [("icon", "star", 400, 740, 190, {"a": "spin"}), ("text", "1 fun thing", 840, 740, 62, "#2fa85a", {"w": "plan"}), ("mark", "check", 880, 520, 55, {"w": "day"})],
 [("icon", "wash", 400, 740, 190, {"a": "pulse"}), ("text", "Sat 9 am", 830, 740, 70, "#2fa85a", {"w": "early"}), ("mark", "check", 880, 520, 55, {"w": "morning"})],
 [("icon", "sun", 400, 700, 220, {"a": "spin", "w": "weeks"}), ("icon", "heart", 740, 640, 120, {"w": "real", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "weekend"}), ("burst", 540, 700, 280, {"w": "feel"})],
 None,
]
