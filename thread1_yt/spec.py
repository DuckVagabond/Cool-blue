CUTE = True
FEATURES = dict(trans=True)
BADGES = ["UNKNOWN NUMBER", "THE STORY", "THE RUSH", "CALL BACK", "ASK SOMETHING", "HANG UP", "VERDICT"]
THEME = dict(bad=("#0a0a1e", "#1a1030"), good=("#0a1a30", "#1a3a50"), scene="neon", accent="#ff6a6a")
TITLE = ("WOULD YOU SEND IT?", "")
HOOKTEXT = [("UNKNOWN NUMBER", 440, 100, "#ff6a6a")]
HOOKSFX = True
PUSH = 0.05
YSHIFT = -100
CAP_Y = 1130
CAPSIZE = 92
HUD_Y = None
TOP_DY = 150
LOOP = False
QUESTION = ("Would you have sent it?", [("YES", "#ff6a6a"), ("NO WAY", "#4af08a")])
HUD = ("SCAM SKILLS", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [3, 3, 3, 3, 1, 1, 2, 2, 3]
MASCOT = (170, 1030, 0.55)
LABELS = [None]*9
RESULT = "SCAM"
B = ["Mom it's me. New number.|Lost my phone!!", "Send $400 now.|Please hurry!!", "Can't call. Can't talk.|Just send it. NOW."]
SHOTS = [
 [("sms", 540, 780, 640, B, {"t": 0.0, "h": 420, "a": "shake"})],
 [("sms", 540, 800, 640, B, {"all": True, "h": 640, "fl": {0: 0.3}}), ("num", 880, 560, 120, 9, 6, "%d", "#ff3b3b", {"t": 0.0, "t0": 0.0, "t1": 1.6})],
 [("sms", 540, 800, 640, B, {"all": True, "h": 640, "fl": {0: 5.0, 1: 0.3}}), ("num", 880, 560, 120, 6, 3, "%d", "#ff3b3b", {"t": 0.0, "t0": 0.0, "t1": 1.6})],
 [("sms", 540, 800, 640, B, {"all": True, "h": 640, "fl": {0: 5.0, 1: 5.0, 2: 0.3}}), ("num", 880, 560, 120, 3, 0, "%d", "#ff3b3b", {"t": 0.0, "t0": 0.0, "t1": 1.6})],
 [("icon", "phone", 540, 720, 260, {"w": "real", "a": "pulse"}), ("mark", "check", 800, 560, 90, {"w": "call"}), ("text", "CALL THEM", 540, 960, 110, "#8affc0", {"w": "number"})],
 [("icon", "lock", 540, 700, 240, {"w": "only", "a": "pulse"}), ("text", "ASK A SECRET", 540, 960, 100, "#ffd23a", {"w": "know"})],
 [("icon", "clock", 540, 700, 240, {"w": "rushing", "a": "shake"}), ("text", "HANG UP", 540, 960, 130, "#8affc0", {"w": "up"})],
 [("sms", 540, 800, 640, B, {"all": True, "h": 640}), ("text", "SCAM", 540, 860, 240, "#ff3b3b", {"w": "scam", "rot": -0.2}), ("burst", 540, 800, 320, {"w": "scam"})],
 None,
]
