CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#3a3a5a", "#14142a"), good=("#2a5a8a", "#0c2040"), pattern="dots", accent="#7ad8ff")
TITLE = ("Blurry phone photos?", "Here's why")
HUD = ("SHARPNESS", [0.15, 0.1, 0.1, 0.1, 0.45, 0.65, 0.85, 1.0, 0.15])
MOODS = [0, 3, 0, 3, 1, 1, 2, 2, 0]
LABELS = [None, "smudged lens", "digital zoom", "no focus", "clean lens", "step closer", "tap + hold", "sharp every time", None]
RESULT = "sharp photos"
SHOTS = [
 [("icon", "phone", 540, 690, 210, {"a": "shake"}), ("icon", "eye", 820, 620, 100, {"w": "blurry", "a": "pulse"}), ("icon", "cloud", 260, 640, 100, {"w": "photos", "a": "float"})],
 [("icon", "phone", 400, 720, 180, {"a": "shake"}), ("icon", "drop", 720, 640, 120, {"w": "greasy", "a": "float"}), ("bar", 540, 945, 520, 0.7, 0.1, "#ff5a4a", {"label": "clarity", "w": "smudged", "w0": "smudged", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "lens"})],
 [("icon", "eye", 400, 720, 150, {"a": "shake"}), ("num", 770, 700, 90, 1, 5, "%dx zoom", "#ff6a5a", {"w": "zooming", "w0": "zooming", "t1": 1.8}), ("text", "pixelated", 540, 900, 80, "#ff6a5a", {"w": "fingers"}), ("mark", "cross", 880, 520, 55, {"w": "fingers"})],
 [("icon", "phone", 400, 720, 180, {"a": "shake"}), ("icon", "dumbbell", 720, 640, 130, {"w": "shaky", "a": "shake"}), ("text", "no focus", 540, 900, 80, "#ff6a5a", {"w": "focus"}), ("mark", "cross", 880, 520, 55, {"w": "tap"})],
 [("icon", "phone", 400, 720, 180, {"a": "pulse"}), ("icon", "spray", 720, 640, 120, {"w": "wipe", "a": "float"}), ("bar", 540, 945, 520, 0.1, 0.95, "#4ad8a0", {"label": "clarity", "w": "soft", "w0": "soft", "t1": 1.8}), ("mark", "check", 880, 520, 55, {"w": "cloth"})],
 [("icon", "phone", 400, 720, 180, {"a": "pulse"}), ("icon", "eye", 720, 640, 120, {"w": "step", "a": "pulse"}), ("text", "0 pixels lost", 540, 900, 70, "#7ee8a0", {"w": "closer"}), ("mark", "check", 880, 520, 55, {"w": "closer"})],
 [("icon", "phone", 400, 720, 180, {"a": "pulse"}), ("icon", "star", 720, 640, 120, {"w": "focus", "a": "spin"}), ("text", "tap + 2 hands", 540, 900, 70, "#7ee8a0", {"w": "hold"}), ("mark", "check", 880, 520, 55, {"w": "hands"})],
 [("icon", "phone", 400, 700, 200, {"a": "float", "w": "weeks"}), ("icon", "star", 740, 620, 120, {"w": "sharp", "a": "spin"}), ("icon", "heart", 270, 600, 80, {"w": "photos"}), ("burst", 540, 700, 280, {"w": "every"})],
 None,
]
