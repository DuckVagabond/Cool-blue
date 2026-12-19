CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#10041e", "#2a0a2e"), good=("#04101e", "#0a2a3a"), scene="neon", accent="#ffb23a")
TITLE = ("Paying for apps", "you forgot about?")
HUD = ("SAVINGS", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [3, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "trial never ended", "never checked", "paying twice", "trial reminder", "monthly review", "cancel unused", "money stays yours", None]
RESULT = "money stays yours"
SHOTS = [
 [("icon", "phone", 540, 730, 250, {"a": "shake"}), ("num", 840, 600, 80, 0, 47, "$%d/mo", "#ff6a9a", {"w": "paying", "w0": "paying", "t1": 2.0}), ("icon", "coin", 250, 620, 100, {"w": "forgot", "a": "float"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "clock", 780, 700, 120, {"w": "trials", "a": "float"}), ("text", "free trial", 780, 900, 62, "#ff6a9a", {"w": "free"}), ("mark", "cross", 880, 520, 55, {"w": "cancel"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "eye", 780, 700, 120, {"w": "checking", "a": "pulse"}), ("text", "never looked", 780, 900, 62, "#ff6a9a", {"w": "never"}), ("mark", "cross", 880, 520, 55, {"w": "subscriptions"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "coin", 780, 700, 110, {"w": "same", "a": "float"}), ("icon", "coin", 900, 790, 90, {"w": "twice", "a": "float"}), ("mark", "cross", 880, 520, 55, {"w": "twice"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "clock", 780, 700, 120, {"w": "reminder", "a": "pulse"}), ("text", "reminder set", 780, 900, 62, "#4af0ff", {"w": "before"}), ("mark", "check", 880, 520, 55, {"w": "ends"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "check", 780, 700, 120, {"w": "review", "a": "pulse"}), ("text", "1x a month", 780, 900, 62, "#4af0ff", {"w": "once"}), ("mark", "check", 880, 520, 55, {"w": "month"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "cross", 780, 700, 120, {"w": "cancel", "a": "pulse"}), ("text", "not used = out", 780, 900, 56, "#4af0ff", {"w": "anything"}), ("mark", "check", 880, 520, 55, {"w": "month"})],
 [("icon", "phone", 400, 700, 230, {"a": "float", "w": "weeks"}), ("icon", "coin", 740, 640, 130, {"w": "money", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "yours"}), ("burst", 540, 700, 280, {"w": "stays"})],
 None,
]
