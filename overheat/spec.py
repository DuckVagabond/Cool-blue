FEATURES = dict(trans=True)
THEME = dict(bad=("#5a1f1a", "#1e0a0c"), good=("#1f5a7a", "#0a2438"), pattern="waves", accent="#ff7a3a")
TITLE = ("Phone overheating?", "It's killing your battery")
HUD = ("BATTERY HEALTH", [0.3, 0.25, 0.2, 0.12, 0.45, 0.65, 0.85, 1.0, 0.3])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
LABELS = [None, "heat traps", "heat stacks", "heat soaks", "let it breathe", "let it cool", "keep it shaded", "cool + healthy", None]
RESULT = "healthy battery"
SHOTS = [
 [("icon", "phone", 540, 690, 210, {"a": "shake"}), ("icon", "fire", 800, 620, 110, {"w": "overheating", "a": "float"}), ("icon", "thermo", 270, 640, 110, {"w": "killing", "a": "pulse"})],
 [("icon", "phone", 400, 720, 180, {"a": "shake"}), ("icon", "zzz", 700, 600, 140, {"w": "pillow", "a": "float"}), ("gauge", 540, 880, 130, 0.2, 1.0, "#ff5a4a", {"label": "heat", "w0": "pillow", "t1": 1.9}), ("mark", "cross", 880, 520, 55, {"w": "pillow"})],
 [("icon", "phone", 400, 720, 180, {"a": "shake"}), ("icon", "fire", 700, 640, 140, {"w": "gaming", "a": "float"}), ("num", 540, 900, 90, 30, 46, "%d°C", "#ff6a5a", {"w": "charges", "w0": "charges", "t1": 1.9}), ("mark", "cross", 880, 520, 55, {"w": "charges"})],
 [("icon", "car", 400, 720, 200, {"a": "shake"}), ("icon", "sun", 730, 620, 150, {"w": "hot", "a": "spin"}), ("num", 540, 900, 90, 25, 60, "%d°C", "#ff6a5a", {"w": "car", "w0": "car", "t1": 1.9}), ("mark", "cross", 880, 520, 55, {"w": "car"})],
 [("icon", "phone", 540, 700, 190, {"a": "float"}), ("icon", "wifi", 840, 620, 90, {"w": "open", "a": "pulse"}), ("bar", 540, 920, 600, 0.9, 0.2, "#4ad8a0", {"label": "heat", "w": "surface", "w0": "surface", "t1": 1.9}), ("mark", "check", 860, 500, 55, {"w": "hard"})],
 [("icon", "phone", 400, 720, 180, {"a": "pulse"}), ("icon", "cloud", 720, 600, 130, {"w": "cool", "a": "float"}), ("gauge", 540, 880, 130, 1.0, 0.2, "#4ad8a0", {"label": "heat", "w0": "pause", "t1": 1.9}), ("mark", "check", 880, 520, 55, {"w": "cool"})],
 [("icon", "phone", 400, 720, 180, {"a": "pulse"}), ("icon", "sun", 720, 620, 130, {"w": "sun", "a": "spin"}), ("mark", "cross", 720, 620, 80, {"w": "never"}), ("icon", "car", 540, 900, 110, {"w": "car"}), ("mark", "check", 880, 520, 55, {"w": "car"})],
 [("icon", "phone", 400, 700, 200, {"a": "float", "w": "weeks"}), ("icon", "heart", 740, 620, 110, {"w": "healthy", "a": "pulse"}), ("icon", "drop", 270, 600, 80, {"w": "cool"}), ("burst", 540, 700, 280, {"w": "battery"})],
 None,
]
