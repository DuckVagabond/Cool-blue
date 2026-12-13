FEATURES = dict(trans=True)
THEME = dict(bad=("#2a2a50", "#0e0e24"), good=("#3a4aa0", "#14185a"), pattern="stripes", accent="#8aa0ff")
TITLE = ("Boring slides?", "Design isn't why")
HUD = ("ATTENTION", [0.15, 0.1, 0.1, 0.1, 0.45, 0.7, 0.9, 1.0, 0.15])
MOODS = [0, 3, 0, 3, 1, 1, 2, 2, 0]
LABELS = [None, "wall of text", "reading aloud", "too many fonts", "one idea", "say the rest", "2 colors, 1 font", "they remember", None]
RESULT = "they remember"
SHOTS = [
 [("icon", "slide", 540, 700, 200, {"a": "shake"}), ("icon", "zzz", 820, 560, 100, {"t": 0.8, "a": "float"})],
 [("card", 540, 690, 640, 340, [("Lorem ipsum dolor sit amet", "", "#9aa8c8"), ("consectetur adipiscing elit", "", "#9aa8c8"), ("sed do eiusmod tempor", "", "#9aa8c8"), ("incididunt ut labore et dolore", "", "#9aa8c8"), ("magna aliqua ut enim", "", "#9aa8c8")], {"title": "Slide 1", "fs": 24, "tcol": "#e8382f"}), ("mark", "cross", 900, 500, 55, {"t": 1.8})],
 [("icon", "slide", 300, 700, 150, {}), ("icon", "mic", 780, 700, 130, {"t": 0.5, "a": "float"}), ("text", "same words", 540, 880, 70, "#ff9a8a", {"t": 1.0}), ("mark", "cross", 540, 520, 55, {"t": 1.7})],
 [("card", 540, 690, 560, 320, [("Arial", "", "#e8382f"), ("Comic", "", "#2a86d1"), ("Times", "", "#2fb6a0"), ("Impact", "", "#e8682f"), ("Script", "", "#b04af0")], {"title": "10 fonts", "tcol": "#e8382f"}), ("mark", "cross", 880, 500, 55, {"t": 1.8})],
 [("icon", "slide", 540, 700, 200, {"a": "pulse"}), ("text", "1 idea", 540, 520, 80, "#b0c0ff", {"t": 0.5}), ("mark", "check", 860, 520, 55, {"t": 1.6})],
 [("icon", "mic", 270, 700, 140, {"a": "pulse"}), ("speech", "not on the slide", 740, 700, 460, {"fs": 38}), ("mark", "check", 540, 520, 55, {"t": 1.7})],
 [("icon", "star", 300, 700, 140, {"a": "pulse"}), ("icon", "heart", 540, 700, 140, {"a": "pulse", "t": 0.5}), ("text", "1 font", 800, 700, 80, "#b0c0ff", {"t": 0.9}), ("mark", "check", 540, 520, 55, {"t": 1.8})],
 [("icon", "slide", 540, 690, 200, {"a": "pulse"}), ("icon", "trophy", 840, 560, 90, {"a": "float", "t": 0.6}), ("burst", 540, 700, 280, {"t": 0.6})],
 None,
]

SYNC = [
  [None, 'sleep'],
  [None, 'text'],
  [None, 'reading', 'loud', 'loud'],
  [None, 'fonts'],
  [None, 'idea', 'letters'],
  [None, 'not', 'slide'],
  [None, 'colors', 'font', 'font'],
  [None, 'remember', 'talk'],
  None]
