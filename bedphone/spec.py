CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#141638", "#0a0a1e"), good=("#7a5a4a", "#3a2a30"), scene="bedroom", accent="#ffb36a")
TITLE = ("Scrolling in bed?", "It's wrecking your sleep")
HUD = ("SLEEP QUALITY", [0.2, 0.15, 0.1, 0.1, 0.4, 0.6, 0.8, 1.0, 0.2])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "bright screen", "buzzing all night", "too close", "night mode", "do not disturb", "charge far away", "fresh mornings", None]
RESULT = "fresh mornings"
SHOTS = [
 [("icon", "phone", 540, 740, 250, {"a": "shake"}), ("icon", "zzz", 850, 600, 110, {"w": "sleep", "a": "float"}), ("icon", "eye", 250, 640, 100, {"w": "scrolling", "a": "pulse"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "sun", 760, 650, 130, {"w": "full", "a": "spin"}), ("bar", 760, 900, 300, 0.2, 1.0, "#ff5a4a", {"label": "brightness", "w": "brightness", "w0": "scrolling", "t1": 1.7}), ("mark", "cross", 880, 520, 55, {"w": "full"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "inbox", 760, 650, 120, {"w": "notifications", "a": "float"}), ("num", 760, 900, 90, 0, 40, "%d buzzes", "#ff6a5a", {"w": "night", "w0": "notifications", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "night"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "moon", 760, 650, 120, {"w": "pillow", "a": "float"}), ("text", "0 cm", 760, 900, 80, "#ff6a5a", {"w": "right"}), ("mark", "cross", 880, 520, 55, {"w": "pillow"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "moon", 760, 650, 120, {"w": "night", "a": "pulse"}), ("bar", 760, 900, 300, 1.0, 0.2, "#4ad8a0", {"label": "brightness", "w": "lower", "w0": "lower", "t1": 1.7}), ("mark", "check", 880, 520, 55, {"w": "mode"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "shield", 760, 650, 130, {"w": "disturb", "a": "float"}), ("text", "silent", 760, 900, 80, "#7ee8a0", {"w": "sleep"}), ("mark", "check", 880, 520, 55, {"w": "sleep"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("arrow", 520, 840, 900, 840, "#4ad8a0", {"w": "across"}), ("text", "2 m away", 760, 700, 80, "#7ee8a0", {"w": "room"}), ("mark", "check", 880, 520, 55, {"w": "head"})],
 [("icon", "sun", 400, 700, 200, {"a": "spin", "w": "weeks"}), ("icon", "heart", 740, 640, 130, {"w": "fresh", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "faster"}), ("burst", 540, 700, 280, {"w": "wake"})],
 None,
]
