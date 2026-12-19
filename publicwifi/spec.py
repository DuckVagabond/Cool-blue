CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#10041e", "#2a0a2e"), good=("#04101e", "#0a2a3a"), scene="neon", accent="#ffb23a")
TITLE = ("Free public Wi-Fi?", "Stop doing this")
HUD = ("SAFE", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [3, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "open network", "bank on wifi", "auto join", "confirmed wifi", "mobile data", "auto join off", "data stays yours", None]
RESULT = "data stays yours"
SHOTS = [
 [("icon", "phone", 540, 730, 250, {"a": "shake"}), ("icon", "wifi", 840, 600, 120, {"w": "free", "a": "float"}), ("icon", "skull", 250, 620, 90, {"w": "stop", "a": "pulse"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "wifi", 780, 700, 120, {"w": "open", "a": "float"}), ("text", "free_WiFi", 780, 900, 66, "#ff6a9a", {"w": "any"}), ("mark", "cross", 880, 520, 55, {"w": "network"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "coin", 780, 700, 120, {"w": "bank", "a": "float"}), ("text", "bank login", 780, 900, 62, "#ff6a9a", {"w": "logging"}), ("mark", "cross", 880, 520, 55, {"w": "bank"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "wifi", 780, 700, 120, {"w": "auto", "a": "float"}), ("text", "auto join ON", 780, 900, 58, "#ff6a9a", {"w": "join"}), ("mark", "cross", 880, 520, 55, {"w": "left"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "check", 780, 700, 120, {"w": "staff", "a": "pulse"}), ("text", "ask staff", 780, 900, 66, "#4af0ff", {"w": "confirm"}), ("mark", "check", 880, 520, 55, {"w": "confirm"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "shield", 780, 700, 130, {"w": "mobile", "a": "pulse"}), ("text", "mobile data", 780, 900, 62, "#4af0ff", {"w": "data"}), ("mark", "check", 880, 520, 55, {"w": "banking"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "lock", 780, 700, 120, {"w": "vpn", "a": "pulse"}), ("text", "auto join OFF", 780, 900, 54, "#4af0ff", {"w": "off"}), ("mark", "check", 880, 520, 55, {"w": "vpn"})],
 [("icon", "phone", 400, 700, 230, {"a": "float", "w": "weeks"}), ("icon", "shield", 740, 640, 120, {"w": "yours", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "data"}), ("burst", 540, 700, 280, {"w": "stays"})],
 None,
]
