"""Data shared by the renderer and the audio mixer: label timings and sound effects per shot."""
# (text, x, y, color, appear_time, size, rotation)   positions are world coordinates
LABELS = {
 "yellow": [("yellow leaves", 400, 470, "#d9a400", 1.0, 58, -0.06), ("drooping", 690, 600, "#8a5a2b", 1.7, 58, 0.05), ("mushy soil", 540, 1100, "#7a4a2a", 2.5, 54, 0.0)],
 "mistake": [("every day = too much", 540, 700, "#2a86d1", 1.2, 52, -0.03), ("no drainage", 690, 900, "#e8382f", 2.2, 50, 0.04)],
 "check": [("wet? wait!", 760, 820, "#e8382f", 1.6, 60, 0.04)],
 "unpot": [("rotten roots", 470, 800, "#e8382f", 1.1, 54, -0.05), ("cut them off", 700, 1010, "#2f9e5a", 2.0, 50, 0.05)],
 "pot": [("fresh soil", 540, 900, "#8a5a2b", 0.9, 52, -0.05), ("drainage hole", 690, 1262, "#2a86d1", 1.9, 46, 0.04)],
 "trim": [("dead leaves out", 540, 360, "#e8382f", 1.0, 56, -0.04)],
 "light": [("bright, indirect", 620, 520, "#f0a500", 0.9, 56, -0.05)],
 "water": [("top 3 cm dry", 410, 860, "#8a5a2b", 0.8, 50, -0.05), ("water until it drains", 540, 1255, "#2a86d1", 3.3, 48, 0.0)],
 "weeks": [("new leaves", 330, 380, "#2f9e5a", 2.0, 60, -0.06)],
 "lush": [("same plant!", 540, 330, "#2f9e5a", 0.6, 66, -0.03)],
}
# (local time, sfx name)
SFX = {
 "hook": [(0.05, "whoosh")],
 "yellow": [(0.1, "whoosh")],
 "mistake": [(0.5, "pour")],
 "check": [(0.9, "thud")],
 "unpot": [(0.4, "whoosh"), (1.8, "snip"), (2.05, "snip"), (2.3, "snip")],
 "pot": [(0.5, "thud"), (2.6, "ding")],
 "trim": [(0.8, "snip"), (1.15, "snip"), (1.5, "snip"), (1.85, "snip")],
 "light": [(0.4, "sparkle")],
 "water": [(0.4, "pour")],
 "weeks": [(0.1, "whoosh"), (0.9, "grow")],
 "lush": [(0.3, "sparkle")],
 "end": [(0.3, "pop"), (1.1, "ding")],
}
