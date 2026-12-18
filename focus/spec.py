CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#c8ccd2", "#a8adb4"), good=("#f4f0e6", "#e0d8c8"), scene="desk", accent="#3a8aff")
TITLE = ("Can't focus at work?", "Fix your desk")
HUD = ("FOCUS", [0.15, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.15])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (190, 1290, 0.72)
LABELS = [None, "phone = distraction", "no breaks", "messy = distracted", "out of sight", "25 + 5", "clear desk", "twice as fast", None]
RESULT = "finish faster"
SHOTS = [
 [("icon", "bulb", 540, 740, 230, {"a": "shake"}), ("icon", "phone", 850, 640, 120, {"w": "focus", "a": "float"}), ("icon", "skull", 250, 640, 90, {"w": "working", "a": "pulse"})],
 [("icon", "phone", 400, 760, 200, {"a": "shake"}), ("icon", "eye", 760, 740, 120, {"w": "plain", "a": "pulse"}), ("text", "every 3 min", 600, 940, 70, "#ff6a5a", {"w": "sight"}), ("mark", "cross", 880, 520, 55, {"w": "sight"})],
 [("icon", "clock", 400, 760, 200, {"a": "shake"}), ("num", 790, 740, 90, 0, 4, "%d h", "#ff6a5a", {"w": "hours", "w0": "hours", "t1": 1.7}), ("mark", "cross", 880, 520, 55, {"w": "break"})],
 [("stack", "box", 400, 760, 100, 3, 150, 0, {"w": "cluttered"}), ("text", "messy", 540, 940, 80, "#ff6a5a", {"w": "messy"}), ("mark", "cross", 880, 520, 55, {"w": "desk"})],
 [("icon", "phone", 400, 760, 200, {"a": "pulse"}), ("icon", "lock", 760, 740, 120, {"w": "drawer", "a": "float"}), ("mark", "check", 880, 520, 55, {"w": "sight"})],
 [("icon", "clock", 400, 760, 200, {"a": "pulse"}), ("text", "25 + 5", 790, 740, 100, "#7ee8a0", {"w": "twenty"}), ("mark", "check", 880, 520, 55, {"w": "five"})],
 [("icon", "box", 400, 760, 160, {"a": "pulse"}), ("icon", "bulb", 760, 740, 130, {"w": "clear", "a": "float"}), ("mark", "check", 880, 520, 55, {"w": "need"})],
 [("icon", "trophy", 400, 700, 210, {"a": "float", "w": "weeks"}), ("icon", "heart", 740, 640, 120, {"w": "faster", "a": "pulse"}), ("icon", "clock", 270, 600, 90, {"w": "finish"}), ("burst", 540, 700, 280, {"w": "much"})],
 None,
]
