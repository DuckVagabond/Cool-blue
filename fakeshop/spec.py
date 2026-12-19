CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#10041e", "#2a0a2e"), good=("#04101e", "#0a2a3a"), scene="neon", accent="#ffb23a")
TITLE = ("Shopping online?", "Avoid fake stores")
HUD = ("SAFE", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [3, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "unknown site", "too good to be true", "debit card risk", "check reviews", "trust your gut", "safer payment", "orders arrive", None]
RESULT = "orders arrive"
SHOTS = [
 [("icon", "bag", 540, 730, 250, {"a": "shake"}), ("text", "-90% OFF!", 840, 600, 56, "#ff6a9a", {"w": "fake", "a": "pulse"}), ("icon", "skull", 250, 620, 90, {"w": "avoid", "a": "float"})],
 [("icon", "bag", 400, 740, 210, {"a": "shake"}), ("text", "unknown-shop.xyz", 800, 760, 40, "#ff6a9a", {"w": "unknown"}), ("mark", "cross", 880, 520, 55, {"w": "sites"})],
 [("icon", "bag", 400, 740, 210, {"a": "shake"}), ("num", 790, 740, 90, 100, 9, "$%d", "#ff6a9a", {"w": "prices", "w0": "trusting", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "true"})],
 [("icon", "bag", 400, 740, 210, {"a": "shake"}), ("icon", "coin", 780, 700, 120, {"w": "debit", "a": "float"}), ("text", "debit card", 780, 900, 62, "#ff6a9a", {"w": "paying"}), ("mark", "cross", 880, 520, 55, {"w": "card"})],
 [("icon", "bag", 400, 740, 210, {"a": "pulse"}), ("icon", "star", 780, 700, 120, {"w": "reviews", "a": "pulse"}), ("text", "real address", 780, 900, 62, "#4af0ff", {"w": "web"}), ("mark", "check", 880, 520, 55, {"w": "address"})],
 [("icon", "bag", 400, 740, 210, {"a": "pulse"}), ("icon", "eye", 780, 700, 120, {"w": "crazy", "a": "pulse"}), ("text", "too good?", 780, 900, 66, "#4af0ff", {"w": "looks"}), ("mark", "check", 880, 520, 55, {"w": "probably"})],
 [("icon", "bag", 400, 740, 210, {"a": "pulse"}), ("icon", "shield", 780, 700, 130, {"w": "credit", "a": "pulse"}), ("text", "safer pay", 780, 900, 66, "#4af0ff", {"w": "wallet"}), ("mark", "check", 880, 520, 55, {"w": "wallet"})],
 [("icon", "bag", 400, 700, 230, {"a": "float", "w": "weeks"}), ("icon", "box", 740, 640, 120, {"w": "order", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "arrives"}), ("burst", 540, 700, 280, {"w": "every"})],
 None,
]
