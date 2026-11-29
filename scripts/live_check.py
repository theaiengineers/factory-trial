#!/usr/bin/env python3
"""A pretend check of the live system, to try the factory's watch (docs/WATCH.md there).

"Live" here is one word in units/live_state.txt: `well`, `not well`, or anything else for "could not tell".
After the pretend undo has run, the live system is well again.

Exit 0: well. Exit 10: not well. Exit 3: could not tell.
"""
import os
import pathlib
import sys

undone = pathlib.Path(os.environ.get("RUNNER_TEMP", "/tmp")) / "pretend-undone"
state = "well" if undone.exists() else (pathlib.Path(__file__).resolve().parents[1] / "units" / "live_state.txt").read_text().strip()
print(f"The pretend live system says: {state}")
sys.exit(0 if state == "well" else 10 if state == "not well" else 3)
