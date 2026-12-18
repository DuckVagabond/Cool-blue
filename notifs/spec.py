CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#10041e", "#2a0a2e"), good=("#04101e", "#0a2a3a"), scene="neon", accent="#ffb23a")
TITLE = ("Phone buzzing all day?", "Fix it")
HUD = ("CALM", [0.15, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.15])
MOODS = [0, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "too many alerts", "badge overload", "no quiet hours", "3 apps only", "badges off", "focus mode", "calm head", None]
RESULT = "calm head"
SHOTS = [
 [("icon", "phone", 540, 730, 250, {"a": "shake"}), ("icon", "clock", 850, 590, 120, {"w": "buzzing", "a": "pulse"}), ("icon", "skull", 250, 620, 90, {"w": "day", "a": "float"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("num", 780, 740, 90, 2, 99, "%d alerts", "#ff6a9a", {"w": "every", "w0": "every", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "notify"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "mail", 760, 700, 120, {"w": "badges", "a": "float"}), ("text", "red badges", 760, 900, 66, "#ff6a9a", {"w": "red"}), ("mark", "cross", 880, 520, 55, {"w": "badges"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("bar", 760, 760, 300, 0.5, 0.98, "#ff4a8a", {"label": "focus", "w": "quiet", "w0": "quiet", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "focus"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "bell" if False else "chat", 760, 700, 120, {"w": "three", "a": "pulse"}), ("text", "3 apps only", 760, 900, 70, "#4af0ff", {"w": "three"}), ("mark", "check", 880, 520, 55, {"w": "three"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "shield", 760, 700, 130, {"w": "badges", "a": "float"}), ("text", "badges off", 760, 900, 66, "#4af0ff", {"w": "off"}), ("mark", "check", 880, 520, 55, {"w": "terms"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("bar", 760, 760, 300, 0.98, 0.7, "#4af0ff", {"label": "focus", "w": "focus", "w0": "focus", "t1": 1.8}), ("mark", "check", 880, 520, 55, {"w": "sleep"})],
 [("icon", "phone", 400, 700, 230, {"a": "float", "w": "weeks"}), ("icon", "heart", 740, 640, 120, {"w": "head", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "new"}), ("burst", 540, 700, 280, {"w": "calm"})],
 None,
]
