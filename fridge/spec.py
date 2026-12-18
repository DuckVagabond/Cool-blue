CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#cfcac4", "#a8a29c"), good=("#fff0d4", "#f0d4a8"), scene="kitchen", accent="#ff8a3a")
TITLE = ("Food spoils too fast?", "Check your fridge")
HUD = ("FRESHNESS", [0.15, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.15])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "too warm", "no airflow", "door is warmest", "4°C or colder", "leave gaps", "shelves, not the door", "lasts much longer", None]
RESULT = "lasts longer"
SHOTS = [
 [("icon", "apple", 540, 720, 230, {"a": "shake"}), ("icon", "skull", 850, 600, 100, {"w": "bad", "a": "float"}), ("icon", "thermo", 250, 620, 110, {"w": "fridge", "a": "pulse"})],
 [("icon", "thermo", 400, 740, 200, {"a": "shake"}), ("num", 790, 740, 90, 4, 10, "%d°C", "#ff6a5a", {"w": "warm", "w0": "too", "t1": 1.7}), ("mark", "cross", 880, 520, 55, {"w": "warm"})],
 [("stack", "box", 400, 740, 100, 3, 150, 0, {"w": "packing"}), ("text", "no airflow", 540, 940, 70, "#ff6a5a", {"w": "full"}), ("mark", "cross", 880, 520, 55, {"w": "full"})],
 [("icon", "egg", 400, 740, 190, {"a": "shake"}), ("icon", "cup", 760, 720, 140, {"w": "door", "a": "float"}), ("text", "warmest spot", 600, 940, 70, "#ff6a5a", {"w": "storing"}), ("mark", "cross", 880, 520, 55, {"w": "door"})],
 [("icon", "thermo", 400, 740, 200, {"a": "pulse"}), ("num", 790, 740, 90, 10, 4, "%d°C", "#7ee8a0", {"w": "four", "w0": "keep", "t1": 1.7}), ("mark", "check", 880, 520, 55, {"w": "colder"})],
 [("stack", "box", 380, 740, 100, 2, 260, 0, {"w": "gaps"}), ("icon", "cloud", 540, 640, 110, {"w": "air", "a": "float"}), ("mark", "check", 880, 520, 55, {"w": "move"})],
 [("icon", "egg", 400, 740, 190, {"a": "pulse"}), ("icon", "cup", 760, 720, 140, {"w": "milk", "a": "float"}), ("mark", "check", 880, 520, 55, {"w": "inside"})],
 [("icon", "apple", 400, 700, 220, {"a": "float", "w": "weeks"}), ("icon", "heart", 740, 640, 120, {"w": "food", "a": "pulse"}), ("icon", "clock", 270, 600, 90, {"w": "longer"}), ("burst", 540, 700, 280, {"w": "lasts"})],
 None,
]
