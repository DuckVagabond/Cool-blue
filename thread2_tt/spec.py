CUTE = True
FEATURES = dict(trans=True)
BADGES = ["TEXT ONE", "TEXT TWO", "PICK ONE", "THE ANSWER", "THE CLUES", "THE RULE", "VERDICT"]
THEME = dict(bad=("#0a0a1e", "#1a1030"), good=("#0a1a30", "#1a3a50"), scene="bedroom", accent="#ffd23a")
TITLE = ("ONE IS A SCAM", "")
HOOKTEXT = [("ONE IS A SCAM", 440, 130, "#ff6a6a")]
HOOKSFX = True
PUSH = 0.05
YSHIFT = 0
CAP_Y = 1330
CAPSIZE = 92
HUD_Y = None
TOP_DY = 190
LOOP = False
QUESTION = ("Which one was the scam?", [("TEXT 1", "#ff6a6a"), ("TEXT 2", "#4af08a")])
HUD = ("SCAM SKILLS", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [3, 3, 3, 3, 1, 1, 2, 2, 3]
MASCOT = (170, 1190, 0.6)
LABELS = [None]*9
RESULT = "TEXT 2"
A = ("Messages", "Verify", "Your code is 482193.|Do not share it with anyone.", "now")
B = ("Messages", "Toll Desk", "Unpaid toll $4.20. Pay today|or pay more: tollpay.example/x", "now")
SHOTS = [
 [("lock", 540, 880, 700, [A, B], {"t": 0.0, "all": True, "a": "shake"})],
 [("lock", 540, 860, 700, [A, B], {"all": True}), ("text", "TEXT 1", 540, 470, 100, "#ffd23a", {"w": "one"})],
 [("lock", 540, 860, 700, [A, B], {"all": True}), ("text", "TEXT 2", 540, 470, 100, "#ffd23a", {"w": "two"})],
 [("lock", 540, 860, 700, [A, B], {"all": True}), ("num", 880, 560, 130, 3, 0, "%d", "#ff3b3b", {"t0": 0.2, "t1": 1.5})],
 [("lock", 540, 860, 700, [A, B], {"all": True, "fl": {1: 0.3}}), ("text", "TEXT 2", 540, 470, 110, "#ff6a6a", {"w": "two"})],
 [("icon", "clock", 540, 640, 220, {"w": "deadline", "a": "pulse"}), ("text", "LINK + DEADLINE", 540, 940, 80, "#ff6a6a", {"w": "link"})],
 [("icon", "shield", 540, 700, 240, {"w": "pressure", "a": "pulse"}), ("text", "PRESSURE = RED FLAG", 540, 960, 70, "#8affc0", {"w": "red"})],
 [("lock", 540, 800, 700, [A, B], {"all": True, "fl": {1: 0.0}}), ("text", "SCAM", 540, 860, 240, "#ff3b3b", {"w": "right", "rot": -0.2}), ("burst", 540, 800, 320, {"w": "right"})],
 None,
]
