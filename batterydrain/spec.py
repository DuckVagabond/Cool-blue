CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#0a0a1e", "#1a1030"), good=("#0a1a30", "#1a3a50"), scene="bedroom", accent="#ffd23a")
TITLE = ("Battery dead by noon?", "Do this")
HUD = ("BATTERY", [0.1, 0.1, 0.1, 0.1, 0.4, 0.6, 0.8, 1.0, 0.1])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "screen drain", "background apps", "location tracking", "auto brightness", "refresh off", "while using only", "lasts all day", None]
RESULT = "lasts all day"
SHOTS = [
 [("icon", "phone", 540, 730, 250, {"a": "shake"}), ("num", 820, 600, 90, 100, 1, "%d%%", "#ff6a6a", {"w": "dead", "w0": "battery", "t1": 2.0}), ("icon", "sun", 250, 620, 90, {"w": "noon", "a": "float"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "sun", 780, 700, 130, {"w": "brightness", "a": "pulse"}), ("text", "100% bright", 780, 900, 62, "#ff6a6a", {"w": "max"}), ("mark", "cross", 880, 520, 55, {"w": "day"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "cloud", 780, 700, 130, {"a": "float", "w": "refreshing"}), ("text", "always running", 780, 900, 58, "#ff6a6a", {"w": "apps"}), ("mark", "cross", 880, 520, 55, {"w": "background"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "eye", 780, 700, 130, {"a": "pulse", "w": "location"}), ("text", "always on", 780, 900, 66, "#ff6a6a", {"w": "always"}), ("mark", "cross", 880, 520, 55, {"w": "on"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "sun", 780, 700, 130, {"w": "auto", "a": "pulse"}), ("text", "auto", 780, 900, 70, "#8affc0", {"w": "brightness"}), ("mark", "check", 880, 520, 55, {"w": "brightness"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "cloud", 780, 700, 130, {"w": "background", "a": "float"}), ("text", "refresh off", 780, 900, 62, "#8affc0", {"w": "off"}), ("mark", "check", 880, 520, 55, {"w": "refresh"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "eye", 780, 700, 130, {"w": "location", "a": "pulse"}), ("text", "only while using", 780, 900, 54, "#8affc0", {"w": "while"}), ("mark", "check", 880, 520, 55, {"w": "using"})],
 [("icon", "phone", 400, 700, 230, {"a": "float", "w": "weeks"}), ("icon", "heart", 740, 640, 120, {"w": "lasts", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "day"}), ("burst", 540, 700, 280, {"w": "all"})],
 None,
]
