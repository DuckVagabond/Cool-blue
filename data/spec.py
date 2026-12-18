CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#5a2a4a", "#1e0a1a"), good=("#1a5a6a", "#082630"), pattern="waves", accent="#ff7ad8")
TITLE = ("Mobile data gone?", "Here's why")
HUD = ("DATA LEFT", [0.1, 0.1, 0.05, 0.02, 0.35, 0.6, 0.85, 1.0, 0.1])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
LABELS = [None, "auto-play", "cloud backup", "background updates", "auto-play off", "Wi-Fi only", "data saver on", "lasts all month", None]
RESULT = "lasts all month"
SHOTS = [
 [("icon", "phone", 540, 690, 210, {"a": "shake"}), ("icon", "drop", 820, 620, 100, {"w": "vanishes", "a": "float"}), ("icon", "clock", 260, 640, 100, {"w": "days", "a": "pulse"})],
 [("icon", "phone", 400, 720, 180, {"a": "shake"}), ("icon", "eye", 720, 640, 120, {"w": "videos", "a": "pulse"}), ("num", 540, 900, 90, 0, 500, "%d MB/h", "#ff6a5a", {"w": "auto", "w0": "auto", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "play"})],
 [("icon", "phone", 400, 720, 180, {"a": "shake"}), ("icon", "cloud", 720, 640, 140, {"w": "photos", "a": "float"}), ("num", 540, 900, 90, 0, 2, "%d GB", "#ff6a5a", {"w": "backing", "w0": "backing", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "data"})],
 [("icon", "phone", 400, 720, 180, {"a": "shake"}), ("icon", "box", 720, 640, 130, {"w": "apps", "a": "float"}), ("text", "silent drain", 540, 900, 80, "#ff6a5a", {"w": "background"}), ("mark", "cross", 880, 520, 55, {"w": "updating"})],
 [("icon", "phone", 400, 720, 180, {"a": "pulse"}), ("icon", "eye", 720, 640, 120, {"w": "turn", "a": "pulse"}), ("mark", "cross", 720, 640, 80, {"w": "auto"}), ("mark", "check", 880, 520, 55, {"w": "apps"})],
 [("icon", "phone", 400, 720, 180, {"a": "pulse"}), ("icon", "wifi", 720, 640, 130, {"w": "wi", "a": "pulse"}), ("text", "Wi-Fi only", 540, 900, 80, "#7ee8a0", {"w": "backups"}), ("mark", "check", 880, 520, 55, {"w": "only"})],
 [("icon", "phone", 400, 720, 180, {"a": "pulse"}), ("icon", "shield", 720, 640, 130, {"w": "data", "a": "float"}), ("bar", 540, 945, 520, 0.2, 0.9, "#4ad8a0", {"label": "data left", "w": "saver", "w0": "saver", "t1": 1.8}), ("mark", "check", 880, 520, 55, {"w": "saver"})],
 [("icon", "phone", 400, 700, 200, {"a": "float", "w": "weeks"}), ("icon", "coin", 740, 620, 110, {"w": "month", "a": "spin"}), ("icon", "heart", 270, 600, 80, {"w": "lasts"}), ("burst", 540, 700, 280, {"w": "whole"})],
 None,
]
