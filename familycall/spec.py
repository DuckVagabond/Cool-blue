CUTE = True
FEATURES = dict(trans=True)
BADGES = ["SCAM TRICK 1", "SCAM TRICK 2", "SCAM TRICK 3", "DEFENSE 1", "DEFENSE 2", "DEFENSE 3", "WEEKS LATER"]
THEME = dict(bad=("#0a0a1e", "#1a1030"), good=("#0a1a30", "#1a3a50"), scene="bedroom", accent="#ff6a6a")
TITLE = ("Mom calls, crying,", "needs money. WAIT.")
HOOKSCALE = 1.2
FLASH = {4: "STOP. HANG UP."}
QUESTION = ("Would you spot a fake voice?", [("YES", "#4af08a"), ("NO", "#ff6a6a")])
HUD = ("FAMILY SAFE", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [3, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "cloned voice", "fake panic", "fake caller ID", "hang up first", "secret code word", "one minute check", "family protected", None]
RESULT = "family protected"
SHOTS = [
 [("icon", "phone", 540, 830, 230, {"a": "shake"}), ("icon", "heart", 230, 700, 100, {"w": "mom", "a": "pulse"}), ("icon", "coin", 850, 700, 100, {"w": "money", "a": "float"})],
 [("wave", 540, 780, 640, 220, 1.4, 1.0, "#ff6a6a", {"w": "cloned"}), ("icon", "mic", 540, 960, 110, {"w": "voices", "a": "pulse"}), ("mark", "cross", 880, 520, 55, {"w": "clips"})],
 [("icon", "phone", 330, 780, 230, {"a": "shake"}), ("speech", "SEND MONEY NOW!", 760, 700, 520, {"fs": 54, "h": 140, "col": "#ffd0d0", "w": "panic"}), ("icon", "clock", 800, 920, 100, {"w": "rush", "a": "pulse"}), ("mark", "cross", 880, 520, 55, {"w": "rush"})],
 [("icon", "phone", 700, 780, 230, {"a": "shake"}), ("text", "MOM", 330, 740, 100, "#ff6a6a", {"w": "caller"}), ("text", "(not mom)", 330, 860, 56, "#ffaaaa", {"w": "faked"}), ("mark", "cross", 880, 520, 55, {"w": "faked"})],
 [("icon", "phone", 400, 780, 230, {"a": "pulse"}), ("icon", "check", 770, 740, 140, {"w": "call", "a": "pulse"}), ("text", "call them back", 770, 920, 56, "#8affc0", {"w": "yourself"}), ("mark", "check", 880, 520, 55, {"w": "yourself"})],
 [("icon", "lock", 540, 760, 190, {"a": "pulse", "w": "secret"}), ("text", "CODE WORD", 540, 940, 92, "#8affc0", {"w": "code"}), ("icon", "heart", 250, 700, 90, {"w": "family", "a": "pulse"}), ("mark", "check", 880, 520, 55, {"w": "today"})],
 [("icon", "clock", 360, 780, 220, {"a": "pulse", "w": "emergency"}), ("num", 830, 790, 100, 0, 60, "%d sec", "#8affc0", {"w": "one", "w0": "one", "t1": 1.6}), ("mark", "check", 880, 520, 55, {"w": "check"})],
 [("icon", "phone", 400, 740, 230, {"a": "float", "w": "now"}), ("icon", "shield", 760, 700, 150, {"w": "harder", "a": "pulse"}), ("icon", "heart", 270, 600, 90, {"w": "family"}), ("burst", 540, 740, 300, {"w": "family"})],
 None,
]
