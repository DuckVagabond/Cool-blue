CUTE = True
FEATURES = dict(trans=True)
BADGES = ["THE CALL", "THE PANIC", "THE CODE", "RULE 1", "RULE 2", "RULE 3", "ROUND 2"]
THEME = dict(bad=("#0a0a1e", "#1a1030"), good=("#0a1a30", "#1a3a50"), scene="bedroom", accent="#ffb02e")
TITLE = ("DUCK GETS SCAMMED", "EPISODE 2")
HOOKSCALE = 1.3
PUSH = 0.05
YSHIFT = 0
CAP_Y = 1330
CAPSIZE = 92
HUD_Y = None
TOP_DY = 190
QUESTION = ("Would you have picked up?", [("NEVER", "#ff6a6a"), ("FOLLOW EP 3", "#ffd23a")])
HUD = ("SCAM SKILLS", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 0.6, 0.1])
MOODS = [3, 3, 3, 3, 1, 1, 2, 1, 3]
MASCOT = (170, 1190, 0.75)
LABELS = [None]*9
RESULT = "round two: duck"
SHOTS = [
 [("icon", "phone", 540, 720, 280, {"t": 0.0, "a": "shake"}), ("text", "UNKNOWN CALLER", 580, 960, 76, "#ff6a6a", {"t": 0.0})],
 [("icon", "phone", 400, 760, 230, {"a": "shake"}), ("text", "I'M YOUR BANK", 780, 740, 60, "#ff6a6a", {"w": "bank"}), ("mark", "cross", 880, 520, 55, {"w": "bank"})],
 [("icon", "phone", 400, 760, 230, {"a": "shake"}), ("icon", "clock", 780, 700, 140, {"w": "now", "a": "pulse"}), ("text", "ACT NOW!", 780, 900, 80, "#ff6a6a", {"w": "danger"})],
 [("icon", "phone", 400, 760, 230, {"a": "shake"}), ("text", "4 8 2 1 9 3", 770, 760, 72, "#ff3b3b", {"w": "code"}), ("text", "SECRET CODE", 770, 900, 54, "#ffd23a", {"w": "read"})],
 [("mark", "cross", 540, 720, 230, {"w": "hang"}), ("text", "HANG UP", 540, 985, 120, "#8affc0", {"w": "up"})],
 [("icon", "phone", 400, 740, 220, {"a": "pulse"}), ("icon", "check", 780, 700, 130, {"w": "card", "a": "pulse"}), ("text", "CARD NUMBER", 770, 900, 62, "#8affc0", {"w": "number"})],
 [("icon", "lock", 560, 660, 230, {"w": "never", "a": "pulse"}), ("text", "NEVER SHARE", 580, 900, 100, "#ffd23a", {"w": "share"}), ("text", "A CODE", 580, 1010, 100, "#ffd23a", {"w": "code"})],
 [("text", "DUCK 1", 540, 760, 220, "#ffd23a", {"w": "duck", "rot": -0.1}), ("text", "FOX 1", 540, 960, 220, "#ff9a3a", {"w": "round"}), ("burst", 540, 860, 340, {"w": "duck"})],
 None,
]
