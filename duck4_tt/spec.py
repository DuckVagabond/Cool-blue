CUTE = True
FEATURES = dict(trans=True)
BADGES = ["THE OFFER", "THE ASK", "THE LOSS", "RULE 1", "RULE 2", "RULE 3", "ROUND 4"]
THEME = dict(bad=("#0a0a1e", "#1a1030"), good=("#0a1a30", "#1a3a50"), scene="bedroom", accent="#ffb02e")
TITLE = ("DUCK GETS SCAMMED", "EPISODE 4")
HOOKTEXT = [("$400 A DAY?", 470, 190, "#ffd23a"), ("EASY JOB?", 640, 130, "#ff6a6a")]
PUSH = 0.05
YSHIFT = 0
CAP_Y = 1330
CAPSIZE = 92
HUD_Y = None
TOP_DY = 190
QUESTION = ("Would you have said yes?", [("NEVER", "#ff6a6a"), ("FOLLOW EP 5", "#ffd23a")])
HUD = ("SCAM SKILLS", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 0.5, 0.1])
MOODS = [0, 0, 3, 3, 1, 1, 2, 3, 3]
MASCOT = (170, 1190, 0.75)
LABELS = [None]*9
RESULT = "round four: fox"
J = ("Messages", "Talent Desk", "Remote job: $400 a day|No interview needed", "now")
SHOTS = [
 [("lock", 540, 900, 700, [J], {"t": 0.0, "a": "shake", "fl": {0: 0.1}})],
 [("lock", 540, 800, 700, [J], {"all": True, "fl": {0: 0.3}})],
 [("text", "NO INTERVIEW", 540, 700, 108, "#ff6a6a", {"w": "interview", "a": "pulse"}), ("text", "SEND YOUR ID", 540, 900, 110, "#ffd23a", {"w": "id"})],
 [("icon", "lock", 540, 700, 230, {"w": "identity", "a": "shake"}), ("text", "FOX HAS YOUR ID", 540, 960, 90, "#ff3b3b", {"w": "fox"})],
 [("mark", "cross", 540, 720, 230, {"w": "texts"}), ("text", "JOB TEXTS FIRST?", 540, 985, 84, "#8affc0", {"w": "careful"})],
 [("icon", "shield", 540, 700, 240, {"w": "real", "a": "pulse"}), ("text", "INTERVIEW FIRST", 540, 960, 90, "#8affc0", {"w": "interview"})],
 [("icon", "eye", 540, 700, 240, {"w": "look", "a": "pulse"}), ("text", "LOOK IT UP", 540, 960, 110, "#ffd23a", {"w": "company"})],
 [("text", "DUCK 2", 540, 760, 220, "#ffd23a", {"w": "round", "rot": -0.1}), ("text", "FOX 2", 540, 960, 220, "#ff9a3a", {"w": "fox"}), ("burst", 540, 860, 340, {"w": "fox"})],
 None,
]
