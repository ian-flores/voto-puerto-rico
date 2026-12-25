"""Shortcut for the repository's shared replication packager."""
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
root = here.parent if here.name == 'build' else here.parents[2]
sys.path.insert(0, str(root / 'tools'))
from study import pack

pack(1)
