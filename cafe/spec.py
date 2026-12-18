FEATURES = dict(trans=True)
THEME = dict(bad=("#3a1a28", "#1a0c14"), good=("#6a4a2e", "#3a2418"), scene="cafe", accent="#ffc23a")
TITLE = ("Public Wi-Fi?", "Hackers love it")
HUD = ("ACCOUNT SAFE", [0.2, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.2])
MOODS = [3, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (190, 1290, 0.72)
LABELS = [None, "fake hotspots", "easy to spy", "joins by itself", "real name only", "data is safer", "auto-join off", "accounts safe", None]
RESULT = "accounts safe"
SHOTS = [
 [("icon", "phone", 540, 740, 250, {"a": "shake"}), ("icon", "wifi", 540, 590, 130, {"w": "wi", "a": "pulse"}), ("icon", "skull", 860, 640, 100, {"w": "hackers", "a": "float"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "wifi", 760, 640, 130, {"w": "open", "a": "pulse"}), ("text", "FREE_WIFI", 760, 880, 70, "#ff6a5a", {"w": "network"}), ("mark", "cross", 880, 520, 55, {"w": "any"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "coin", 760, 640, 120, {"w": "banking", "a": "spin"}), ("icon", "eye", 760, 800, 90, {"w": "cafe"}), ("mark", "cross", 880, 520, 55, {"w": "wi"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "wifi", 760, 640, 130, {"w": "auto", "a": "pulse"}), ("text", "auto-join ON", 760, 880, 60, "#ff6a5a", {"w": "switched"}), ("mark", "cross", 880, 520, 55, {"w": "switched"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "chat", 760, 640, 130, {"w": "staff", "a": "float"}), ("text", "real name", 760, 880, 70, "#7ee8a0", {"w": "real"}), ("mark", "check", 880, 520, 55, {"w": "name"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "lock", 760, 640, 130, {"w": "passwords", "a": "pulse"}), ("text", "mobile data", 760, 880, 70, "#7ee8a0", {"w": "mobile"}), ("mark", "check", 880, 520, 55, {"w": "banking"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "shield", 760, 640, 130, {"w": "vpn", "a": "float"}), ("text", "auto-join OFF", 760, 880, 60, "#7ee8a0", {"w": "off"}), ("mark", "check", 880, 520, 55, {"w": "vpn"})],
 [("icon", "phone", 400, 720, 230, {"a": "float", "w": "weeks"}), ("icon", "shield", 760, 620, 130, {"w": "safe", "a": "float"}), ("icon", "heart", 270, 600, 80, {"w": "accounts"}), ("burst", 540, 700, 280, {"w": "stay"})],
 None,
]
