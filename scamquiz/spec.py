CUTE = True
FEATURES = dict(trans=True)
BADGES = ["RED FLAG 1", "RED FLAG 2", "RED FLAG 3", "DO THIS 1", "DO THIS 2", "DO THIS 3", "VERDICT"]
THEME = dict(bad=("#0a0a1e", "#1a1030"), good=("#0a1a30", "#1a3a50"), scene="bedroom", accent="#ff6a6a")
TITLE = ("SCAM or LEGIT?", "3 seconds. GO.")
HOOKSCALE = 1.2
PUSH = 0.06
CAP_Y = 1360
HUD_Y = 1470
QUESTION = ("How many flags did you catch?", [("ALL 3", "#4af08a"), ("0 to 2", "#ff6a6a")])
HUD = ("SCAM SKILLS", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [3, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1235, 0.5)
LABELS = [None, "unknown number", "too good to be true", "pressure to reply", "block it", "forward to 7726", "report it", "verdict", None]
RESULT = "SCAM"
B = ["Hi! We found your|resume online.", "Remote job. $400 a day.|No experience needed.", "Reply YES now to|start today!"]
SHOTS = [
 [("sms", 540, 850, 620, B, {"h": 640, "a": "float"}), ("num", 880, 700, 110, 3, 1, "%d", "#ff6a6a", {"w": "seconds", "w0": "three", "t1": 2.2})],
 [("sms", 540, 800, 620, B, {"all": True, "h": 760, "fl": {0: 0.4}})],
 [("sms", 540, 800, 620, B, {"all": True, "h": 760, "fl": {0: 5.0, 1: 0.4}})],
 [("sms", 540, 800, 620, B, {"all": True, "h": 760, "fl": {0: 5.0, 1: 5.0, 2: 0.4}})],
 [("mark", "cross", 540, 720, 220, {"w": "reply"}), ("text", "BLOCK", 540, 930, 130, "#8affc0", {"w": "block"})],
 [("text", "7726", 540, 760, 250, "#ffd23a", {"w": "seven", "a": "pulse"}), ("text", "forward the text", 540, 960, 60, "#8affc0", {"w": "forward"})],
 [("icon", "shield", 540, 740, 230, {"w": "report", "a": "pulse"}), ("text", "reportfraud.ftc.gov", 540, 960, 56, "#8affc0", {"w": "report"})],
 [("sms", 540, 800, 620, B, {"all": True, "h": 760}), ("text", "SCAM", 540, 860, 230, "#ff3b3b", {"w": "scam", "rot": -0.2}), ("burst", 540, 800, 320, {"w": "scam"})],
 None,
]
