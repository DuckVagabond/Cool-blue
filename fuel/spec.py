FEATURES = dict(trans=True)
THEME = dict(bad=("#4a2a1a", "#1a0e0a"), good=("#2a6a4a", "#0c3022"), pattern="stripes", accent="#ffb36a")
TITLE = ("Wasting fuel?", "You don't notice")
HUD = ("FUEL SAVED", [0.0, 0.0, 0.0, 0.0, 0.3, 0.6, 0.8, 1.0, 0.0])
MOODS = [0, 3, 0, 3, 1, 1, 2, 2, 0]
LABELS = [None, "soft tires = drag", "jerky = waste", "extra weight", "check monthly", "smooth driving", "empty the trunk", "fewer fill-ups", None]
RESULT = "fewer fill-ups"
SHOTS = [
 [("icon", "car", 540, 690, 230, {"a": "shake"}), ("icon", "pump", 860, 620, 100, {"w": "fuel", "a": "float"}), ("stack", "coin", 240, 600, 55, 3, 0, 70, {"w": "waste"})],
 [("icon", "tire", 540, 700, 190, {"a": "shake"}), ("bar", 540, 930, 600, 0.9, 0.3, "#ff5a4a", {"label": "pressure", "w": "low", "w0": "low", "t1": 2.0}), ("mark", "cross", 860, 520, 55, {"w": "pressure"})],
 [("gauge", 540, 760, 230, 0.2, 1.0, "#ff5a4a", {"label": "jerky", "w0": "braking", "t1": 1.9}), ("mark", "cross", 880, 520, 55, {"w": "starts"})],
 [("icon", "car", 540, 690, 220, {"w": "carrying"}), ("stack", "box", 300, 540, 100, 3, 120, 0, {"w": "stuff"}), ("num", 540, 920, 90, 0, 80, "+%d kg", "#ff6a5a", {"w": "stuff", "w0": "stuff", "t1": 2.0}), ("mark", "cross", 880, 520, 55, {"w": "need"})],
 [("icon", "tire", 540, 700, 190, {"a": "pulse"}), ("bar", 540, 930, 600, 0.3, 0.9, "#4ad8a0", {"label": "pressure", "w": "pressure", "w0": "pressure", "t1": 1.9}), ("mark", "check", 860, 520, 55, {"w": "month"})],
 [("gauge", 540, 760, 230, 1.0, 0.25, "#4ad8a0", {"label": "smooth", "w0": "accelerate", "t1": 1.9}), ("mark", "check", 880, 520, 55, {"w": "ahead"})],
 [("icon", "car", 540, 700, 220, {"w": "empty"}), ("stack", "box", 300, 540, 100, 3, 120, 0, {"w": "trunk"}), ("mark", "cross", 300, 540, 45, {"w": "trunk"}), ("mark", "cross", 420, 540, 45, {"w": "remove"}), ("mark", "cross", 540, 540, 45, {"w": "roof"}), ("mark", "check", 880, 520, 55, {"w": "rack"})],
 [("icon", "car", 480, 700, 210, {"a": "float", "w": "weeks"}), ("icon", "pump", 860, 700, 100, {"w": "pump"}), ("mark", "check", 860, 540, 50, {"w": "pump"}), ("burst", 540, 700, 280, {"w": "less"})],
 None,
]
