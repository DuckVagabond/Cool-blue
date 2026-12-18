CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#e6e4de", "#cdcbc4"), good=("#f4f0e6", "#e0d8c8"), scene="desk", accent="#3a8aff")
TITLE = ("Can't switch off on Friday?", "Do this")
HUD = ("CALM", [0.15, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.15])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (190, 1290, 0.72)
LABELS = [None, "open loops", "no Monday plan", "no real rest", "close the loops", "top 3 for Monday", "work muted", "calm Monday", None]
RESULT = "calm Monday"
SHOTS = [
 [("icon", "bulb", 540, 740, 230, {"a": "shake"}), ("icon", "clock", 850, 640, 110, {"w": "afternoon", "a": "pulse"}), ("icon", "skull", 250, 640, 90, {"w": "switch", "a": "pulse"})],
 [("icon", "box", 400, 760, 190, {"a": "shake"}), ("num", 830, 740, 72, 0, 7, "%d open tasks", "#ff6a5a", {"w": "half", "w0": "tasks", "t1": 1.7}), ("mark", "cross", 880, 520, 55, {"w": "finished"})],
 [("icon", "clock", 400, 760, 200, {"a": "shake"}), ("text", "Monday = chaos", 850, 740, 52, "#ff6a5a", {"w": "plan"}), ("mark", "cross", 880, 520, 55, {"w": "monday"})],
 [("icon", "mail", 400, 760, 200, {"a": "shake"}), ("icon", "inbox", 760, 740, 120, {"w": "email", "a": "float"}), ("mark", "cross", 880, 520, 55, {"w": "weekend"})],
 [("icon", "box", 400, 760, 190, {"a": "pulse"}), ("icon", "check", 760, 740, 120, {"w": "small", "a": "float"}), ("mark", "check", 880, 520, 55, {"w": "ones"})],
 [("icon", "bulb", 400, 760, 190, {"a": "pulse"}), ("text", "1  2  3", 810, 740, 90, "#2fa85a", {"w": "three"}), ("mark", "check", 880, 520, 55, {"w": "monday"})],
 [("icon", "lock", 400, 760, 190, {"a": "pulse"}), ("icon", "shield", 760, 740, 130, {"w": "mute", "a": "float"}), ("mark", "check", 880, 520, 55, {"w": "weekend"})],
 [("icon", "trophy", 400, 700, 210, {"a": "float", "w": "weeks"}), ("icon", "heart", 740, 640, 120, {"w": "calm", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "rest"}), ("burst", 540, 700, 280, {"w": "start"})],
 None,
]
