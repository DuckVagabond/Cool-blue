CUTE = True
FEATURES = dict(trans=True)
BADGES = ["RED FLAG 1", "RED FLAG 2", "RED FLAG 3", "DO THIS 1", "DO THIS 2", "DO THIS 3", "VERDICT"]
THEME = dict(bad=("#0a0a1e", "#1a1030"), good=("#0a1a30", "#1a3a50"), scene="bedroom", accent="#ff6a6a")
TITLE = ("TOLL TEXT?", "SCAM CHECK")
HOOKSCALE = 1.3
PUSH = 0.05
YSHIFT = 0
CAP_Y = 1330
CAPSIZE = 92
HUD_Y = None
TOP_DY = 190
QUESTION = ("Did you get this text?", [("YES", "#ff6a6a"), ("NO", "#4af08a")])
HUD = ("SCAM SKILLS", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [3, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (170, 1190, 0.75)
LABELS = [None]*9
RESULT = "probably a scam"
N0 = ("Messages", "Toll Services", "Unpaid toll: $6.99|Pay by 11:59 PM today", "now")
N1 = ("Messages", "Toll Services", "Pay here to avoid a fee:|tollpay-secure.help/x", "now")
N2 = ("Messages", "Toll Services", "Final notice. Pay now|or face a late fee.", "now")
SHOTS = [
 [("lock", 540, 850, 700, [N0], {"t": 0.0, "a": "shake", "fl": {0: 0.2}})],
 [("lock", 540, 780, 700, [N0, N1, N2], {"all": True, "fl": {0: 0.3}})],
 [("lock", 540, 780, 700, [N0, N1, N2], {"all": True, "fl": {0: 0.0, 1: 0.3}})],
 [("lock", 540, 780, 700, [N0, N1, N2], {"all": True, "fl": {0: 0.0, 1: 0.0, 2: 0.3}})],
 [("mark", "cross", 540, 720, 230, {"w": "click"}), ("text", "DELETE", 540, 940, 140, "#8affc0", {"w": "delete"})],
 [("icon", "shield", 540, 730, 240, {"w": "check", "a": "pulse"}), ("text", "type the real site", 540, 950, 64, "#8affc0", {"w": "website"})],
 [("text", "ic3.gov", 540, 760, 170, "#ffd23a", {"w": "report", "a": "pulse"}), ("text", "report it (US)", 540, 930, 60, "#8affc0", {"w": "dot"})],
 [("lock", 540, 800, 700, [N0, N1, N2], {"all": True, "fl": {0: 0.0, 1: 0.0, 2: 0.0}}), ("text", "SCAM", 540, 800, 250, "#ff3b3b", {"w": "scam", "rot": -0.2}), ("burst", 540, 800, 320, {"w": "scam"})],
 None,
]
