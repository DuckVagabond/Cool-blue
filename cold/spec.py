FEATURES = dict(trans=True)
THEME = dict(bad=("#0a1230", "#2a3a6a"), good=("#1a1038", "#ff9a5a"), scene="cold", accent="#9ad8ff")
TITLE = ("Phone dies in the cold?", "Here's why")
HUD = ("BATTERY", [0.3, 0.2, 0.15, 0.1, 0.45, 0.65, 0.85, 1.0, 0.3])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (870, 1290, 0.72)
LABELS = [None, "cold pocket", "charging cold", "full brightness", "body heat", "warm up first", "battery saver", "no more shutdowns", None]
RESULT = "no more shutdowns"
SHOTS = [
 [("icon", "phone", 540, 730, 250, {"a": "shake"}), ("text", "1%", 540, 735, 120, "#ff5a4a", {"w": "thirty", "a": "pulse"}), ("icon", "thermo", 850, 590, 120, {"w": "cold", "a": "float"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("text", "12%", 400, 745, 80, "#ff5a4a", {"w": "outside"}), ("icon", "thermo", 760, 640, 120, {"w": "pocket", "a": "float"}), ("num", 760, 880, 90, 5, -5, "%d°C", "#9ad8ff", {"w": "pocket", "w0": "outside", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "outside"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "fire", 760, 640, 120, {"w": "charging", "a": "float"}), ("text", "damage", 760, 880, 80, "#ff6a5a", {"w": "freezing"}), ("mark", "cross", 880, 520, 55, {"w": "freezing"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "sun", 760, 640, 130, {"w": "brightness", "a": "spin"}), ("bar", 760, 880, 300, 0.2, 1.0, "#ff5a4a", {"label": "brightness", "w": "full", "w0": "brightness", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "full"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "heart", 760, 640, 120, {"w": "body", "a": "pulse"}), ("text", "37°C", 760, 880, 80, "#7ee8a0", {"w": "close"}), ("mark", "check", 880, 520, 55, {"w": "inside"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "clock", 760, 640, 120, {"w": "warm", "a": "pulse"}), ("num", 760, 880, 90, 0, 15, "%d min", "#7ee8a0", {"w": "warm", "w0": "warm", "t1": 1.8}), ("mark", "check", 880, 520, 55, {"w": "charge"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "shield", 760, 640, 130, {"w": "saver", "a": "float"}), ("bar", 760, 880, 300, 1.0, 0.3, "#4ad8a0", {"label": "brightness", "w": "lower", "w0": "lower", "t1": 1.8}), ("mark", "check", 880, 520, 55, {"w": "lower"})],
 [("icon", "phone", 400, 720, 230, {"a": "float", "w": "weeks"}), ("text", "100%", 400, 725, 80, "#4ad8a0", {"w": "weeks"}), ("icon", "heart", 760, 620, 110, {"w": "shutdowns", "a": "pulse"}), ("burst", 540, 700, 280, {"w": "no"})],
 None,
]
