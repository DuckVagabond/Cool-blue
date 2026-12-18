CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#0a0a1e", "#1a1030"), good=("#0a1a30", "#1a3a50"), scene="bedroom", accent="#4af0ff")
TITLE = ("Lose your phone,", "lose your photos?")
HUD = ("SAFE", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "no backup", "one copy only", "storage full", "auto backup", "second copy", "monthly check", "memories safe", None]
RESULT = "memories safe"
SHOTS = [
 [("icon", "phone", 540, 730, 250, {"a": "shake"}), ("icon", "skull", 840, 600, 100, {"w": "lose", "a": "float"}), ("icon", "heart", 250, 620, 90, {"w": "photos", "a": "pulse"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("text", "no backup", 780, 760, 66, "#ff6a6a", {"w": "never"}), ("mark", "cross", 880, 520, 55, {"w": "backing"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "box", 780, 700, 120, {"w": "only", "a": "float"}), ("text", "1 copy", 780, 900, 70, "#ff6a6a", {"w": "copy"}), ("mark", "cross", 880, 520, 55, {"w": "copy"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("bar", 760, 760, 300, 0.6, 1.0, "#ff4a4a", {"label": "storage", "w": "storage", "w0": "ignoring", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "warnings"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "cloud", 780, 700, 130, {"w": "automatic", "a": "float"}), ("text", "auto backup", 780, 900, 62, "#8affc0", {"w": "backup"}), ("mark", "check", 880, 520, 55, {"w": "backup"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "box", 780, 700, 120, {"w": "second", "a": "float"}), ("text", "2 copies", 780, 900, 66, "#8affc0", {"w": "drive"}), ("mark", "check", 880, 520, 55, {"w": "cloud"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "clock", 780, 700, 120, {"w": "month", "a": "pulse"}), ("text", "1x a month", 780, 900, 62, "#8affc0", {"w": "once"}), ("mark", "check", 880, 520, 55, {"w": "works"})],
 [("icon", "phone", 400, 700, 230, {"a": "float", "w": "weeks"}), ("icon", "lock", 740, 640, 120, {"w": "safe", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "memories"}), ("burst", 540, 700, 280, {"w": "your"})],
 None,
]
