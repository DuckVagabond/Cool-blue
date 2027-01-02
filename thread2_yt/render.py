import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "shared")); sys.path.insert(0, HERE)
os.environ.setdefault("VIDEO_DIR", HERE)
import ez, spec
ez.FEATURES.update(getattr(spec, "FEATURES", {}))
ez.main(HERE, spec)
