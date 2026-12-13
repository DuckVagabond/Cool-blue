FEATURES = dict(trans=True)
THEME = dict(bad=("#17403a", "#08201c"), good=("#1f7a5c", "#0a3a2c"), pattern="dots", accent="#5ee8a0")
TITLE = ("Years of study", "Still can't speak?")
HUD = ("FLUENCY", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [0, 3, 0, 3, 1, 1, 2, 2, 0]
LABELS = [None, "lists don't stick", "apps don't talk back", "forgotten fast", "phrases stick", "say it out loud", "little and often", "real conversation", None]
RESULT = "real conversation"
SHOTS = [
 [("icon", "book", 300, 700, 170, {"a": "float"}), ("icon", "chat", 780, 700, 160, {"t": 0.6, "a": "float"}), ("text", "3 years later...", 540, 880, 70, "#ff9a8a", {"t": 0.7}), ("text", "?", 780, 700, 90, "#ff6a5a", {"t": 1.0})],
 [("card", 540, 690, 560, 300, [("hola", "hello", "#2a86d1"), ("gato", "cat", "#e8682f"), ("casa", "house", "#2fb6a0"), ("...", "500 more", "#e8382f")], {"title": "word list", "fs": 32}), ("mark", "cross", 860, 480, 60, {"t": 1.7})],
 [("icon", "phone", 300, 700, 170, {"a": "float"}), ("icon", "chat", 780, 700, 150, {"t": 0.5}), ("mark", "cross", 780, 700, 90, {"t": 1.2}), ("text", "0 min speaking", 540, 900, 70, "#ff6a5a", {"t": 0.8})],
 [("chart", 540, 690, 680, 320, [1.0, 0.8, 0.6, 0.4, 0.25, 0.15, 0.1], "#ff5a4a", {"t0": 0.5, "t1": 2.0}), ("icon", "clock", 840, 500, 70, {"t": 0.5}), ("mark", "cross", 220, 520, 50, {"t": 1.8})],
 [("speech", "Where is the station?", 540, 620, 780, {"fs": 40}), ("speech", "I would like a coffee", 540, 790, 740, {"fs": 40, "t": 0.9, "col": "#c8f5dc"}), ("mark", "check", 930, 520, 55, {"t": 1.7})],
 [("icon", "mic", 270, 700, 150, {"a": "pulse"}), ("wave", 730, 700, 440, 220, 1.0, 0.8, "#5ee8a0", {"t": 0.5}), ("mark", "check", 540, 520, 55, {"t": 1.6})],
 [("ring", 540, 690, 150, 0.0, 1.0, "#5ee8a0", {"label": "15 min", "t0": 0.4, "t1": 1.8}), ("text", "every day", 540, 900, 70, "#a8f5cc", {"t": 1.0}), ("mark", "check", 860, 520, 55, {"t": 1.8})],
 [("speech", "Nice to meet you!", 380, 640, 560, {}), ("speech", "Me too!", 730, 800, 380, {"t": 0.9, "col": "#c8f5dc"}), ("icon", "heart", 930, 560, 70, {"a": "pulse", "t": 1.2}), ("burst", 540, 700, 280, {"t": 0.6})],
 None,
]

SYNC = [[None, 'language', 'years', 'speak'],
  [None, 'lists'],
  [None, 'apps', 'never', 'speaking'],
  [None, 'once', 'hours'],
  [None, 'phrases', 'words'],
  [None, 'talk', 'yourself'],
  [None, 'every', 'day'],
  [None, 'hold', 'real', 'conversation'],
  None]
