CUTE = True
FEATURES = dict(trans=True)
BADGES = ["SIGN 1", "SIGN 2", "SIGN 3", "TIP 1", "TIP 2", "TIP 3", "WEEKS LATER"]
THEME = dict(bad=("#e8dccb", "#cdbfa8"), good=("#ffe8c8", "#f0c898"), scene="living", accent="#7a5aff")
TITLE = ("ADHD or a busy brain?", "3 common signs")
HUD = ("CLARITY", [0.15, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.15])
MOODS = [3, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "daily lost items", "unfinished tasks", "time blindness", "is it constant?", "build a system", "ask a professional", "answers + a system", None]
RESULT = "answers + system"
SHOTS = [
 [("icon", "bulb", 540, 720, 230, {"a": "shake"}), ("icon", "chat", 850, 620, 110, {"w": "busy", "a": "float"}), ("text", "Not a diagnosis", 540, 830, 62, "#4a2abf", {"w": "signs", "a": "pulse"})],
 [("icon", "phone", 330, 740, 190, {"a": "shake"}), ("icon", "lock", 660, 740, 130, {"w": "keys", "a": "float"}), ("text", "?  ?  ?", 540, 900, 80, "#ff6a5a", {"w": "phone"}), ("mark", "cross", 880, 520, 55, {"w": "day"})],
 [("stack", "box", 330, 740, 90, 4, 120, 0, {"w": "tasks"}), ("num", 540, 900, 80, 10, 0, "%d done: 0", "#ff6a5a", {"w": "ten", "w0": "starting", "t1": 1.7}), ("mark", "cross", 880, 520, 55, {"w": "none"})],
 [("icon", "clock", 400, 740, 200, {"a": "shake"}), ("text", "Late again", 800, 740, 62, "#ff6a5a", {"w": "late"}), ("mark", "cross", 880, 520, 55, {"w": "vanishes"})],
 [("icon", "eye", 400, 740, 190, {"a": "pulse"}), ("text", "daily life?", 800, 740, 62, "#7a5aff", {"w": "constant"}), ("mark", "check", 880, 520, 55, {"w": "life"})],
 [("icon", "clock", 400, 740, 190, {"a": "pulse"}), ("icon", "lock", 760, 700, 120, {"w": "hook", "a": "float"}), ("text", "timer + list", 640, 880, 62, "#2fa85a", {"w": "timers"}), ("mark", "check", 880, 520, 55, {"w": "keys"})],
 [("icon", "shield", 400, 740, 200, {"a": "float"}), ("text", "doctor", 800, 740, 70, "#2fa85a", {"w": "doctor"}), ("mark", "check", 880, 520, 55, {"w": "diagnose"})],
 [("icon", "trophy", 400, 700, 210, {"a": "float", "w": "weeks"}), ("icon", "heart", 740, 640, 120, {"w": "answers", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "system"}), ("burst", 540, 700, 280, {"w": "works"})],
 None,
]
