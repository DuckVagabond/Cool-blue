CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#10041e", "#2a0a2e"), good=("#04101e", "#0a2a3a"), scene="neon", accent="#ffb23a")
TITLE = ("Earbuds sound muffled?", "Do this")
HUD = ("SOUND", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "bad seal", "clogged mesh", "too loud", "right size", "clean mesh", "safe volume", "clear sound", None]
RESULT = "clear sound"
SHOTS = [
 [("icon", "mic", 540, 730, 240, {"a": "shake"}), ("icon", "cloud", 840, 600, 100, {"w": "muffled", "a": "float"}), ("icon", "heart", 250, 620, 90, {"w": "sound", "a": "pulse"})],
 [("icon", "mic", 400, 740, 200, {"a": "shake"}), ("text", "too small", 780, 760, 66, "#ff6a9a", {"w": "size"}), ("mark", "cross", 880, 520, 55, {"w": "tips"})],
 [("icon", "mic", 400, 740, 200, {"a": "shake"}), ("icon", "cloud", 780, 700, 120, {"w": "dirty", "a": "float"}), ("text", "clogged", 780, 900, 66, "#ff6a9a", {"w": "mesh"}), ("mark", "cross", 880, 520, 55, {"w": "mesh"})],
 [("icon", "mic", 400, 740, 200, {"a": "shake"}), ("bar", 760, 760, 300, 0.5, 1.0, "#ff4a8a", {"label": "volume", "w": "maxed", "w0": "volume", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "maxed"})],
 [("icon", "mic", 400, 740, 200, {"a": "pulse"}), ("text", "tight seal", 780, 760, 66, "#4af0ff", {"w": "seal"}), ("mark", "check", 880, 520, 55, {"w": "seal"})],
 [("icon", "mic", 400, 740, 200, {"a": "pulse"}), ("icon", "spray", 780, 700, 120, {"w": "clean", "a": "float"}), ("text", "dry brush", 780, 900, 66, "#4af0ff", {"w": "dry"}), ("mark", "check", 880, 520, 55, {"w": "brush"})],
 [("icon", "mic", 400, 740, 200, {"a": "pulse"}), ("bar", 760, 760, 300, 1.0, 0.6, "#4af0ff", {"label": "volume", "w": "volume", "w0": "keep", "t1": 1.8}), ("mark", "check", 880, 520, 55, {"w": "percent"})],
 [("icon", "mic", 400, 700, 220, {"a": "float", "w": "weeks"}), ("icon", "heart", 740, 640, 120, {"w": "safer", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "clear"}), ("burst", 540, 700, 280, {"w": "sound"})],
 None,
]
