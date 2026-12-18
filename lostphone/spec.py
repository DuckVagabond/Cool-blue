FEATURES = dict(trans=True)
THEME = dict(bad=("#05060f", "#1a2040"), good=("#3a3a7a", "#ffb36a"), scene="street", accent="#ffd23f")
TITLE = ("Lose your phone?", "Be ready")
HUD = ("PROTECTED", [0.1, 0.05, 0.05, 0.05, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [3, 3, 3, 0, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "anyone can open it", "can't be found", "photos gone", "passcode + face", "find it fast", "nothing lost", "no big deal", None]
RESULT = "nothing lost"
SHOTS = [
 [("icon", "phone", 540, 740, 250, {"a": "shake", "rot": 0.25}), ("text", "Lost?", 540, 745, 90, "#ffd23f", {"w": "lose", "a": "pulse"}), ("icon", "skull", 860, 590, 100, {"w": "everything", "a": "float"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "lock", 760, 640, 130, {"w": "lock", "a": "float"}), ("mark", "cross", 760, 640, 90, {"w": "lock"}), ("text", "open to all", 760, 880, 70, "#ff6a5a", {"w": "screen"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "eye", 760, 640, 120, {"w": "find", "a": "float"}), ("mark", "cross", 760, 640, 90, {"w": "off"}), ("text", "can't locate", 760, 880, 70, "#ff6a5a", {"w": "turned"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "cloud", 760, 640, 130, {"w": "backup", "a": "float"}), ("mark", "cross", 760, 640, 90, {"w": "backup"}), ("num", 760, 880, 90, 3000, 0, "%d photos", "#ff6a5a", {"w": "photos", "w0": "backup", "t1": 1.8})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "lock", 760, 640, 130, {"w": "passcode", "a": "pulse"}), ("text", "6 digits +", 760, 880, 70, "#7ee8a0", {"w": "strong"}), ("mark", "check", 880, 520, 55, {"w": "face"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "eye", 760, 640, 120, {"w": "find", "a": "pulse"}), ("text", "located", 760, 880, 70, "#7ee8a0", {"w": "settings"}), ("mark", "check", 880, 520, 55, {"w": "settings"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "cloud", 760, 640, 130, {"w": "photos", "a": "float"}), ("num", 760, 880, 90, 0, 3000, "%d saved", "#7ee8a0", {"w": "photos", "w0": "photos", "t1": 1.8}), ("mark", "check", 880, 520, 55, {"w": "nothing"})],
 [("icon", "phone", 400, 720, 230, {"a": "float", "w": "weeks"}), ("icon", "shield", 760, 620, 130, {"w": "lost", "a": "float"}), ("icon", "heart", 270, 600, 80, {"w": "deal"}), ("burst", 540, 700, 280, {"w": "big"})],
 None,
]
