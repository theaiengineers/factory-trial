#!/usr/bin/env python3
"""A pretend undo, to try the factory's watch. It puts nothing back: it leaves a note that live_check.py reads."""
import os
import pathlib

(pathlib.Path(os.environ.get("RUNNER_TEMP", "/tmp")) / "pretend-undone").write_text("undone\n")
print("The previous version would be put back here.")
