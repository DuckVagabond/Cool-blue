FEATURES = dict(trans=True)
THEME = dict(bad=("#2a3450", "#0e1424"), good=("#2a6a8a", "#0c3248"), pattern="grid", accent="#6ab8ff")
TITLE = ("9,999 unread?", "Fix it today")
HUD = ("INBOX CALM", [0.1, 0.1, 0.1, 0.1, 0.4, 0.65, 0.85, 1.0, 0.1])
MOODS = [0, 3, 0, 3, 1, 1, 2, 2, 0]
LABELS = [None, "constant checking", "later = never", "newsletter spam", "set times only", "2-minute rule", "unsubscribe", "inbox calm", None]
RESULT = "12 unread"
SHOTS = [
 [("icon", "mail", 320, 700, 150, {"a": "float"}), ("icon", "mail", 540, 680, 170, {"t": 0.5, "a": "float"}), ("icon", "mail", 760, 700, 150, {"t": 0.7, "a": "float"}), ("num", 540, 900, 80, 0, 9999, "%d unread", "#ff5a4a", {"t0": 0.3, "t1": 1.6})],
 [("icon", "clock", 300, 700, 150, {"a": "pulse"}), ("num", 760, 700, 100, 0, 50, "%dx/day", "#ff6a5a", {"t0": 0.4, "t1": 1.6}), ("mark", "cross", 540, 520, 55, {"t": 1.7})],
 [("stack", "mail", 220, 700, 95, 5, 150, 0, {"t": 0.3}), ("text", "later...", 540, 900, 70, "#ff9a8a", {"t": 1.2}), ("mark", "cross", 880, 520, 55, {"t": 1.8})],
 [("card", 540, 690, 580, 300, [("Big sale!", "", "#e8682f"), ("Daily deals", "", "#e8382f"), ("Newsletter", "", "#2a86d1"), ("Promo", "", "#b04af0")], {"title": "never read"}), ("mark", "cross", 880, 500, 55, {"t": 1.8})],
 [("icon", "clock", 300, 700, 140, {"a": "pulse"}), ("text", "2x a day", 760, 700, 90, "#7ee8a0", {"t": 0.5}), ("mark", "check", 540, 520, 55, {"t": 1.6})],
 [("icon", "mail", 260, 700, 140, {}), ("arrow", 380, 700, 620, 700, "#6ab8ff", {"t": 0.6}), ("icon", "check", 790, 700, 110, {"t": 1.0}), ("text", "2 min", 540, 540, 70, "#a8d8ff", {"t": 0.5})],
 [("card", 540, 690, 580, 300, [("Big sale!", "", "#2fcf6a"), ("Daily deals", "", "#2fcf6a"), ("Newsletter", "", "#2fcf6a"), ("Promo", "", "#2fcf6a")], {"title": "unsubscribe"}), ("mark", "check", 880, 500, 55, {"t": 1.8})],
 [("icon", "inbox", 540, 680, 200, {"a": "pulse"}), ("num", 540, 900, 90, 9999, 12, "%d unread", "#7ee8a0", {"t0": 0.3, "t1": 1.6}), ("burst", 540, 700, 280, {"t": 0.6})],
 None,
]

SYNC = [
  [None, 'inbox', 'thousands', 'emails'],
  [None, 'every', 'minutes'],
  [None, 'later', 'later'],
  [None, 'unsubscribing'],
  [None, 'times', 'times'],
  [None, 'takes', 'minutes', 'two'],
  [None, 'read'],
  [None, 'nearly', 'empty'],
  None]
