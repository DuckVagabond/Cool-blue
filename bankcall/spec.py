CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#0a0a1e", "#1a1030"), good=("#0a1a30", "#1a3a50"), scene="bedroom", accent="#4af0ff")
TITLE = ("Call from your bank?", "Hang up")
HUD = ("SAFE", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [3, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "fake caller ID", "code stolen", "pressure trap", "hang up first", "never share", "slow down", "account safe", None]
RESULT = "account safe"
SHOTS = [
 [("icon", "phone", 540, 730, 250, {"a": "shake"}), ("icon", "coin", 850, 600, 100, {"w": "bank", "a": "float"}), ("icon", "skull", 250, 620, 90, {"w": "hang", "a": "pulse"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("text", "BANK (spoofed)", 780, 760, 54, "#ff6a6a", {"w": "caller"}), ("mark", "cross", 880, 520, 55, {"w": "trusting"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("text", "4 8 2 1 9 3", 780, 760, 66, "#ff6a6a", {"w": "code"}), ("mark", "cross", 880, 520, 55, {"w": "asks"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "clock", 780, 700, 120, {"w": "line", "a": "pulse"}), ("text", "urgent!", 780, 900, 70, "#ff6a6a", {"w": "staying"}), ("mark", "cross", 880, 520, 55, {"w": "line"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "check", 780, 700, 120, {"w": "hang", "a": "pulse"}), ("text", "call the card number", 780, 900, 44, "#8affc0", {"w": "card"}), ("mark", "check", 880, 520, 55, {"w": "card"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "lock", 780, 700, 120, {"w": "never", "a": "pulse"}), ("text", "never share", 780, 900, 62, "#8affc0", {"w": "share"}), ("mark", "check", 880, 520, 55, {"w": "asks"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "clock", 780, 700, 120, {"w": "time", "a": "pulse"}), ("text", "no rush", 780, 900, 70, "#8affc0", {"w": "urgency"}), ("mark", "check", 880, 520, 55, {"w": "trick"})],
 [("icon", "phone", 400, 700, 230, {"a": "float", "w": "weeks"}), ("icon", "shield", 740, 640, 120, {"w": "safe", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "account"}), ("burst", 540, 700, 280, {"w": "stays"})],
 None,
]
