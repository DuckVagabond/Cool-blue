LABELS = {
 "fast": [("too fast = burnout", 540, 330, "#e8382f", 1.2, 60, -0.03)],
 "daily": [("no rest = no gains", 540, 330, "#e8682f", 1.2, 60, -0.03)],
 "hold": [("no air = no energy", 540, 330, "#e8382f", 1.2, 60, -0.03)],
 "slow": [("talk test", 540, 330, "#1fa85a", 1.0, 76, -0.03)],
 "rest": [("rest = stronger", 540, 330, "#2a86d1", 1.0, 66, -0.03)],
 "breath": [("3 in, 2 out", 540, 330, "#1fa85a", 1.0, 76, -0.03)],
 "result": [("30 min easy", 540, 330, "#1fa85a", 0.7, 78, -0.03)],
}
BADGES = {"fast": ("MISTAKE 1", 0), "daily": ("MISTAKE 2", 0), "hold": ("MISTAKE 3", 0), "slow": ("FIX 1", 1), "rest": ("FIX 2", 1), "breath": ("FIX 3", 1), "result": ("WEEKS LATER", 1)}
SFX = {
 "hook": [(0.0, "riser"), (2.0, "buzz")], "fast": [(0.3, "whoosh"), (1.4, "buzz")], "daily": [(0.3, "pop"), (1.6, "buzz")], "hold": [(0.3, "pop"), (1.4, "buzz")],
 "slow": [(0.3, "pop"), (1.0, "pop"), (1.8, "ding")], "rest": [(0.3, "pop"), (1.4, "ding")], "breath": [(0.3, "pop"), (1.0, "pop"), (1.6, "pop"), (2.2, "ding")],
 "result": [(0.2, "sparkle"), (0.8, "ding"), (1.4, "grow")], "end": [(0.2, "whoosh"), (2.0, "buzz")],
}
