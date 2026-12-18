CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#10041e", "#2a0a2e"), good=("#04101e", "#0a2a3a"), scene="neon", accent="#ffb23a")
TITLE = ("Screen time over 6 hours?", "Do this")
HUD = ("FREE TIME", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "always in reach", "endless scroll", "no limits", "out of sight", "apps hidden", "daily limit", "hours back", None]
RESULT = "hours back"
SHOTS = [
 [("icon", "phone", 540, 730, 250, {"a": "shake"}), ("num", 830, 600, 80, 1, 7, "%d h", "#ff6a9a", {"w": "six", "w0": "screen", "t1": 2.0}), ("icon", "clock", 250, 620, 100, {"w": "hours", "a": "float"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("text", "always close", 780, 760, 66, "#ff6a9a", {"w": "reach"}), ("mark", "cross", 880, 520, 55, {"w": "always"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("arrow", 780, 600, 780, 860, "#ff6a9a", {"w": "endless"}), ("text", "scroll...", 780, 930, 70, "#ff6a9a", {"w": "scrolling"}), ("mark", "cross", 880, 520, 55, {"w": "apps"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("bar", 760, 760, 300, 0.3, 1.0, "#ff4a8a", {"label": "time used", "w": "limits", "w0": "mistake", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "limits"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "window", 780, 700, 120, {"w": "another", "a": "float"}), ("text", "other room", 780, 900, 66, "#4af0ff", {"w": "room"}), ("mark", "check", 880, 520, 55, {"w": "room"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "box", 780, 700, 120, {"w": "social", "a": "float"}), ("text", "hidden", 780, 900, 66, "#4af0ff", {"w": "home"}), ("mark", "check", 880, 520, 55, {"w": "screen"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "clock", 780, 700, 120, {"w": "daily", "a": "pulse"}), ("text", "30 min", 780, 900, 66, "#4af0ff", {"w": "limit"}), ("mark", "check", 880, 520, 55, {"w": "app"})],
 [("icon", "phone", 400, 700, 230, {"a": "float", "w": "weeks"}), ("icon", "heart", 740, 640, 120, {"w": "hours", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "back"}), ("burst", 540, 700, 280, {"w": "get"})],
 None,
]
