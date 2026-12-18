CUTE = True
FEATURES = dict(trans=True)
BADGES = ["SIGN 1", "SIGN 2", "SIGN 3", "TIP 1", "TIP 2", "TIP 3", "WEEKS LATER"]
THEME = dict(bad=("#f0e6d4", "#d8cab6"), good=("#fff0d4", "#f0d4a8"), scene="kitchen", accent="#2a9aff")
TITLE = ("Always tired and cranky?", "You might be dehydrated")
HUD = ("HYDRATION", [0.2, 0.15, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.2])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "afternoon headache", "dark urine", "dry mouth", "morning glass", "bottle in sight", "water-rich food", "more energy", None]
RESULT = "more energy"
SHOTS = [
 [("icon", "drop", 540, 720, 230, {"a": "shake"}), ("icon", "zzz", 850, 620, 110, {"w": "tired", "a": "float"}), ("icon", "thermo", 250, 640, 100, {"w": "cranky", "a": "pulse"})],
 [("icon", "bulb", 400, 740, 200, {"a": "shake"}), ("text", "3 pm", 800, 740, 90, "#ff6a5a", {"w": "afternoon"}), ("mark", "cross", 880, 520, 55, {"w": "headaches"})],
 [("icon", "cup", 400, 740, 200, {"a": "shake"}), ("bar", 780, 760, 300, 0.2, 0.9, "#e0a020", {"label": "darker", "w": "yellow", "w0": "dark", "t1": 1.7}), ("mark", "cross", 880, 520, 55, {"w": "urine"})],
 [("icon", "sun", 400, 740, 200, {"a": "spin"}), ("text", "dry", 800, 740, 90, "#ff6a5a", {"w": "lips"}), ("mark", "cross", 880, 520, 55, {"w": "mouth"})],
 [("icon", "cup", 400, 740, 200, {"a": "pulse"}), ("icon", "sun", 760, 700, 120, {"w": "wake", "a": "spin"}), ("mark", "check", 880, 520, 55, {"w": "glass"})],
 [("icon", "drop", 400, 740, 200, {"a": "float"}), ("icon", "eye", 760, 700, 120, {"w": "sight", "a": "pulse"}), ("mark", "check", 880, 520, 55, {"w": "bottle"})],
 [("icon", "apple", 400, 740, 200, {"a": "pulse"}), ("icon", "leaf", 760, 700, 130, {"w": "veg", "a": "float"}), ("mark", "check", 880, 520, 55, {"w": "water"})],
 [("icon", "drop", 400, 700, 210, {"a": "float", "w": "weeks"}), ("icon", "heart", 740, 640, 120, {"w": "energy", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "headaches"}), ("burst", 540, 700, 280, {"w": "more"})],
 None,
]
