CUTE = True
FEATURES = dict(trans=True)
BADGES = ["THE TEXT", "THE TAP", "THE LOSS", "RULE 1", "RULE 2", "RULE 3", "ROUND 1"]
THEME = dict(bad=("#0a0a1e", "#1a1030"), good=("#0a1a30", "#1a3a50"), scene="bedroom", accent="#ffb02e")
TITLE = ("DUCK GETS SCAMMED", "EPISODE 1")
HOOKSCALE = 1.3
PUSH = 0.05
YSHIFT = 0
CAP_Y = 1330
CAPSIZE = 92
HUD_Y = None
TOP_DY = 190
QUESTION = ("Should the duck trust the fox?", [("NEVER", "#ff6a6a"), ("FOLLOW EP 2", "#ffd23a")])
HUD = ("SCAM SKILLS", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 0.3, 0.1])
MOODS = [3, 0, 3, 3, 1, 1, 2, 3, 3]
MASCOT = (170, 1190, 0.75)
LABELS = [None]*9
RESULT = "round one: fox"
P = ("Messages", "Prize Center", "You won a free phone!|Claim within 10 minutes", "now")
L = ("Messages", "Prize Center", "Log in to claim:|prize-claim.example/x", "now")
SHOTS = [
 [("lock", 540, 850, 700, [P], {"t": 0.0, "a": "shake", "fl": {0: 0.2}})],
 [("lock", 540, 800, 700, [P], {"all": True, "fl": {0: 0.3}})],
 [("lock", 540, 800, 700, [P, L], {"all": True, "fl": {1: 0.3}}), ("text", "TAP", 640, 1160, 120, "#ff6a6a", {"w": "taps", "a": "pulse"})],
 [("icon", "lock", 540, 700, 240, {"w": "owns", "a": "shake"}), ("text", "FOX OWNS IT", 540, 940, 110, "#ff3b3b", {"w": "fox"})],
 [("mark", "cross", 540, 720, 230, {"w": "never"}), ("text", "prize links", 540, 985, 100, "#ff6a6a", {"w": "prize"})],
 [("icon", "shield", 540, 730, 240, {"w": "real", "a": "pulse"}), ("text", "open the real app", 540, 950, 70, "#8affc0", {"w": "yourself"})],
 [("icon", "lock", 540, 720, 230, {"w": "password", "a": "pulse"}), ("text", "2-STEP ON", 540, 940, 120, "#ffd23a", {"w": "two"})],
 [("text", "FOX 1", 540, 760, 220, "#ff9a3a", {"w": "fox", "rot": -0.1}), ("text", "DUCK 0", 540, 960, 220, "#ffd23a", {"w": "round"}), ("burst", 540, 860, 340, {"w": "fox"})],
 None,
]
