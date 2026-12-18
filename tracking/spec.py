CUTE = True
FEATURES = dict(trans=True)
THEME = dict(bad=("#10041e", "#2a0a2e"), good=("#04101e", "#0a2a3a"), scene="neon", accent="#ff4aa8")
TITLE = ("Your apps track you", "Turn these 3 off")
HUD = ("PRIVACY", [0.1, 0.05, 0.05, 0.05, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [3, 3, 3, 3, 1, 1, 2, 2, 0]
MASCOT = (880, 1290, 0.72)
LABELS = [None, "always on", "activity tracked", "mic open", "while using only", "ask not to track", "mic access trimmed", "more privacy", None]
RESULT = "more privacy"
SHOTS = [
 [("icon", "phone", 540, 730, 250, {"a": "shake"}), ("icon", "eye", 850, 590, 120, {"w": "tracking", "a": "pulse"}), ("icon", "skull", 250, 620, 90, {"w": "off", "a": "float"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "eye", 760, 700, 130, {"w": "location", "a": "pulse"}), ("text", "24/7", 760, 900, 80, "#ff6a9a", {"w": "always"}), ("mark", "cross", 880, 520, 55, {"w": "on"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "bag", 760, 700, 120, {"w": "activity", "a": "float"}), ("num", 760, 900, 70, 0, 300, "%d trackers", "#ff6a9a", {"w": "track", "w0": "letting", "t1": 1.8}), ("mark", "cross", 880, 520, 55, {"w": "activity"})],
 [("icon", "phone", 400, 740, 210, {"a": "shake"}), ("icon", "chat", 760, 700, 120, {"w": "microphone", "a": "float"}), ("text", "listening", 760, 900, 70, "#ff6a9a", {"w": "random"}), ("mark", "cross", 880, 520, 55, {"w": "microphone"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "eye", 760, 700, 130, {"w": "while", "a": "pulse"}), ("text", "only while using", 700, 900, 56, "#4af0ff", {"w": "using"}), ("mark", "check", 880, 520, 55, {"w": "app"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "shield", 760, 700, 130, {"w": "ask", "a": "float"}), ("text", "Ask app not to track", 700, 900, 52, "#4af0ff", {"w": "track"}), ("mark", "check", 880, 520, 55, {"w": "ads"})],
 [("icon", "phone", 400, 740, 210, {"a": "pulse"}), ("icon", "chat", 760, 700, 120, {"w": "microphone", "a": "float"}), ("mark", "cross", 760, 700, 90, {"w": "remove"}), ("mark", "check", 880, 520, 55, {"w": "need"})],
 [("icon", "shield", 400, 700, 220, {"a": "float", "w": "weeks"}), ("icon", "heart", 740, 640, 120, {"w": "privacy", "a": "pulse"}), ("icon", "star", 270, 600, 80, {"w": "creepy"}), ("burst", 540, 700, 280, {"w": "more"})],
 None,
]
