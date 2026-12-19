CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#0a0a1e", "#1a1030"), good=("#0a1a30", "#1a3a50"), scene="bedroom", accent="#4af0ff")
TITLE = ("Scanned a QR code", "on a parking meter?")
HUD = ("SAFE", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [3, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "fake sticker", "wrong address", "card stolen", "skip stickers", "check the link", "official app", "no surprise charges", None]
RESULT = "no surprise charges"
SHOTS = [
 [("icon", "qr", 540, 730, 250, {"a": "shake"}), ("icon", "skull", 850, 600, 100, {"w": "meter", "a": "float"}), ("icon", "eye", 250, 620, 90, {"w": "read", "a": "pulse"})],
 [("icon", "qr", 400, 740, 210, {"a": "shake"}), ("text", "pasted sticker", 830, 760, 50, "#ff6a6a", {"w": "stickers"}), ("mark", "cross", 880, 520, 55, {"w": "public"})],
 [("icon", "qr", 400, 740, 210, {"a": "shake"}), ("text", "pay-park-now.xyz", 840, 760, 40, "#ff6a6a", {"w": "web"}), ("mark", "cross", 880, 520, 55, {"w": "address"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "skull", 780, 700, 120, {"w": "card", "a": "float"}), ("text", "card stolen", 780, 900, 62, "#ff6a6a", {"w": "page"}), ("mark", "cross", 880, 520, 55, {"w": "page"})],
 [("icon", "qr", 400, 740, 210, {"a": "pulse"}), ("text", "looks pasted? skip", 840, 760, 40, "#8affc0", {"w": "pasted"}), ("mark", "check", 880, 520, 55, {"w": "skip"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "eye", 780, 700, 120, {"w": "check", "a": "pulse"}), ("text", "read the link", 780, 900, 58, "#8affc0", {"w": "address"}), ("mark", "check", 880, 520, 55, {"w": "tap"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "shield", 780, 700, 130, {"w": "official", "a": "pulse"}), ("text", "official app", 780, 900, 62, "#8affc0", {"w": "app"}), ("mark", "check", 880, 520, 55, {"w": "instead"})],
 [("icon", "phone", 400, 700, 230, {"a": "float", "w": "weeks"}), ("icon", "lock", 740, 640, 120, {"w": "no", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "surprise"}), ("burst", 540, 700, 280, {"w": "charges"})],
 None,
]
