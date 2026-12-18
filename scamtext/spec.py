CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#141638", "#0a0a1e"), good=("#7a5a4a", "#3a2a30"), scene="bedroom", accent="#ff5a5a")
TITLE = ("Got this text?", "Don't click the link")
HUD = ("ACCOUNT SAFE", [0.2, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.2])
MOODS = [3, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "fake link", "confirms you're real", "code = the key", "type it yourself", "block + report", "never share codes", "accounts safe", None]
RESULT = "accounts safe"
SHOTS = [
 [("icon", "phone", 540, 730, 250, {"a": "shake"}), ("text", "Parcel failed!", 540, 780, 60, "#ff5a5a", {"w": "text", "a": "pulse"}), ("icon", "skull", 850, 590, 100, {"w": "click", "a": "float"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "chat", 760, 700, 130, {"w": "links", "a": "float"}), ("text", "fake link", 760, 900, 66, "#ff6a6a", {"w": "unknown"}), ("mark", "cross", 880, 520, 55, {"w": "texts"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "chat", 760, 700, 130, {"w": "replying", "a": "float"}), ("text", "you're real", 760, 900, 66, "#ff6a6a", {"w": "sender"}), ("mark", "cross", 880, 520, 55, {"w": "sender"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("text", "4 8 2 1 9 3", 760, 740, 70, "#ff6a6a", {"w": "codes"}), ("icon", "lock", 760, 880, 100, {"w": "sharing", "a": "float"}), ("mark", "cross", 880, 520, 55, {"w": "receive"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "eye", 760, 700, 130, {"w": "official", "a": "pulse"}), ("text", "type it yourself", 700, 900, 56, "#7ee8a0", {"w": "yourself"}), ("mark", "check", 880, 520, 55, {"w": "link"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "shield", 760, 700, 130, {"w": "block", "a": "float"}), ("text", "block + report", 700, 900, 56, "#7ee8a0", {"w": "report"}), ("mark", "check", 880, 520, 55, {"w": "report"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "lock", 760, 700, 130, {"w": "code", "a": "float"}), ("mark", "cross", 760, 700, 90, {"w": "never"}), ("mark", "check", 880, 520, 55, {"w": "support"})],
 [("icon", "shield", 400, 700, 230, {"a": "float", "w": "weeks"}), ("icon", "heart", 740, 640, 120, {"w": "safe", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "accounts"}), ("burst", 540, 700, 280, {"w": "stay"})],
 None,
]
