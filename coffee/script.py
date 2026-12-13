import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "shared"))
import ez
LABELS = {}
sys.path.insert(0, HERE)
import spec
SFX = ez.auto_sfx([s[0] for s in json.load(open(os.path.join(HERE, "lines.json")))], spec, HERE)
