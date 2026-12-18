CUTE = True
FEATURES = dict(trans=True)
BADGES = ["SIGN 1", "SIGN 2", "SIGN 3", "TIP 1", "TIP 2", "TIP 3", "WEEKS LATER"]
THEME = dict(bad=("#0a0a1e", "#1a1030"), good=("#0a1a30", "#1a3a50"), scene="bedroom", accent="#4af0ff")
TITLE = ("Phone hacked?", "Check 3 signs")
HUD = ("SAFETY", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [3, 3, 3, 3, 1, 1, 2, 2, 1]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "battery drain", "unknown apps", "always hot", "update now", "clean up", "2-step login", "feels safe", None]
RESULT = "feels safe"
SHOTS = [
 [("icon", "phone", 540, 730, 250, {"a": "shake"}), ("icon", "skull", 840, 600, 100, {"w": "hacked", "a": "float"}), ("icon", "eye", 250, 620, 90, {"w": "signs", "a": "pulse"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("num", 780, 740, 90, 100, 5, "%d%%", "#ff6a6a", {"w": "battery", "w0": "battery", "t1": 2.0}), ("mark", "cross", 880, 520, 55, {"w": "faster"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "box", 780, 700, 120, {"w": "apps", "a": "float"}), ("text", "never installed", 780, 900, 56, "#ff6a6a", {"w": "never"}), ("mark", "cross", 880, 520, 55, {"w": "installed"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "thermo", 780, 700, 130, {"w": "hot", "a": "pulse"}), ("text", "hot at idle", 780, 900, 62, "#ff6a6a", {"w": "using"}), ("mark", "cross", 880, 520, 55, {"w": "using"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "shield", 780, 700, 130, {"w": "update", "a": "pulse"}), ("text", "up to date", 780, 900, 62, "#8affc0", {"w": "right"}), ("mark", "check", 880, 520, 55, {"w": "now"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "lock", 780, 700, 120, {"w": "passwords", "a": "pulse"}), ("text", "new passwords", 780, 900, 56, "#8affc0", {"w": "delete"}), ("mark", "check", 880, 520, 55, {"w": "passwords"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "check", 780, 700, 120, {"w": "two", "a": "pulse"}), ("text", "2-step login", 780, 900, 62, "#8affc0", {"w": "verification"}), ("mark", "check", 880, 520, 55, {"w": "verification"})],
 [("icon", "phone", 400, 700, 230, {"a": "float", "w": "weeks"}), ("icon", "shield", 740, 640, 120, {"w": "safe", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "again"}), ("burst", 540, 700, 280, {"w": "feels"})],
 None,
]
