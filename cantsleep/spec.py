CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#141638", "#0a0a1e"), good=("#7a5a4a", "#3a2a30"), scene="bedroom", accent="#ffb36a")
TITLE = ("Can't fall asleep?", "You're doing this wrong")
HUD = ("SLEEP READY", [0.15, 0.1, 0.1, 0.1, 0.4, 0.6, 0.8, 1.0, 0.15])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "caffeine lingers", "light = daytime", "messy rhythm", "caffeine curfew", "dim the lights", "same time nightly", "asleep in minutes", None]
RESULT = "asleep in minutes"
SHOTS = [
 [("icon", "moon", 540, 720, 230, {"a": "float"}), ("icon", "clock", 840, 600, 110, {"w": "fall", "a": "pulse"}), ("icon", "zzz", 250, 620, 100, {"w": "sleep", "a": "float"})],
 [("icon", "cup", 400, 740, 200, {"a": "shake"}), ("num", 810, 740, 90, 15, 17, "%d:00", "#ff6a5a", {"w": "afternoon", "w0": "coffee", "t1": 1.6}), ("text", "still awake at 11", 540, 940, 60, "#ff6a5a", {"w": "late"}), ("mark", "cross", 880, 520, 55, {"w": "late"})],
 [("icon", "bulb", 400, 740, 200, {"a": "pulse"}), ("bar", 760, 780, 300, 0.2, 1.0, "#ff5a4a", {"label": "light", "w": "bright", "w0": "bright", "t1": 1.7}), ("mark", "cross", 880, 520, 55, {"w": "bedtime"})],
 [("icon", "clock", 400, 740, 200, {"a": "shake"}), ("text", "11pm, 2am, 12pm", 740, 900, 56, "#ff6a5a", {"w": "different"}), ("mark", "cross", 880, 520, 55, {"w": "night"})],
 [("icon", "cup", 400, 740, 200, {"a": "pulse"}), ("num", 830, 740, 80, 0, 8, "%d h before", "#7ee8a0", {"w": "eight", "w0": "stop", "t1": 1.7}), ("mark", "check", 880, 520, 55, {"w": "bed"})],
 [("icon", "bulb", 400, 740, 200, {"a": "pulse"}), ("bar", 760, 780, 300, 1.0, 0.2, "#4ad8a0", {"label": "light", "w": "dim", "w0": "dim", "t1": 1.7}), ("mark", "check", 880, 520, 55, {"w": "sleep"})],
 [("icon", "clock", 400, 740, 200, {"a": "pulse"}), ("text", "10:30 pm", 790, 740, 70, "#7ee8a0", {"w": "same"}), ("mark", "check", 880, 520, 55, {"w": "night"})],
 [("icon", "moon", 400, 700, 220, {"a": "float", "w": "weeks"}), ("icon", "heart", 740, 640, 120, {"w": "minutes", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "asleep"}), ("burst", 540, 700, 280, {"w": "fall"})],
 None,
]
