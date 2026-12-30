CUTE = True
FEATURES = dict(trans=True)
BADGES = ["THE TEXT", "THE FEE", "THE CARD", "RULE 1", "RULE 2", "RULE 3", "ROUND 3"]
THEME = dict(bad=("#0a0a1e", "#1a1030"), good=("#0a1a30", "#1a3a50"), scene="bedroom", accent="#ffb02e")
TITLE = ("DUCK GETS SCAMMED", "EPISODE 3")
HOOKSCALE = 1.3
PUSH = 0.05
YSHIFT = 0
CAP_Y = 1330
CAPSIZE = 92
HUD_Y = None
TOP_DY = 190
QUESTION = ("Ever got this text?", [("YES", "#ff6a6a"), ("FOLLOW EP 4", "#ffd23a")])
HUD = ("SCAM SKILLS", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 0.8, 0.1])
MOODS = [3, 0, 3, 3, 1, 1, 2, 1, 3]
MASCOT = (170, 1190, 0.75)
LABELS = [None]*9
RESULT = "round three: duck"
D = ("Messages", "Parcel Desk", "Delivery failed. Pay $1.99|to reschedule today", "now")
D2 = ("Messages", "Parcel Desk", "Reschedule here:|parcel-redeliver.example/x", "now")
SHOTS = [
 [("icon", "box", 540, 780, 260, {"t": 0.0, "a": "shake"}), ("text", "DELIVERY FAILED", 600, 1030, 70, "#ff6a6a", {"t": 0.0})],
 [("lock", 540, 800, 700, [D], {"all": True, "fl": {0: 0.3}})],
 [("text", "$1.99", 540, 760, 260, "#ffd23a", {"w": "tiny", "a": "pulse"}), ("icon", "coin", 850, 560, 120, {"w": "fee", "a": "float"}), ("text", "tiny fee, big trap", 590, 960, 64, "#ff6a6a", {"w": "reschedule"})],
 [("lock", 540, 800, 700, [D, D2], {"all": True, "fl": {1: 0.3}}), ("text", "CARD?", 700, 1100, 100, "#ff3b3b", {"w": "card"})],
 [("mark", "cross", 540, 720, 230, {"w": "tap"}), ("text", "DON'T TAP", 540, 985, 110, "#8affc0", {"w": "link"})],
 [("icon", "box", 540, 700, 240, {"w": "real", "a": "pulse"}), ("icon", "check", 800, 560, 110, {"w": "orders"}), ("text", "open your real orders", 590, 960, 60, "#8affc0", {"w": "orders"})],
 [("icon", "lock", 560, 660, 230, {"w": "never", "a": "pulse"}), ("text", "NEVER PAY", 580, 900, 100, "#ffd23a", {"w": "pay"}), ("text", "VIA TEXT LINKS", 580, 1010, 70, "#ffd23a", {"w": "text"})],
 [("text", "DUCK 2", 540, 760, 220, "#ffd23a", {"w": "duck", "rot": -0.1}), ("text", "FOX 1", 540, 960, 220, "#ff9a3a", {"w": "round"}), ("burst", 540, 860, 340, {"w": "duck"})],
 None,
]
