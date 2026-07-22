#!/usr/bin/env python3
"""Run all tests and report results.

Usage:
    py -3 run_tests.py          # run once
    py -3 run_tests.py --watch  # watch for changes and re-run
"""

import subprocess
import sys
import time
import os


def run_tests() -> bool:
    """Run the full test suite. Returns True if all pass."""
    print("\n" + "=" * 60)
    print("  Running: py -3 -m unittest test_all -v")
    print("=" * 60 + "\n")

    result = subprocess.run(
        [sys.executable, "-m", "unittest", "test_all", "-v"],
        cwd=os.path.dirname(os.path.abspath(__file__)),
    )
    return result.returncode == 0


def watch():
    """Watch .py files for changes and re-run tests."""
    print("Watching for changes... (Ctrl+C to stop)\n")

    # Record initial mtimes
    py_files: dict[str, float] = {}
    base = os.path.dirname(os.path.abspath(__file__))
    for f in os.listdir(base):
        if f.endswith(".py"):
            path = os.path.join(base, f)
            py_files[path] = os.path.getmtime(path)

    run_tests()

    try:
        while True:
            time.sleep(1)
            changed = False
            for f in os.listdir(base):
                if f.endswith(".py"):
                    path = os.path.join(base, f)
                    mtime = os.path.getmtime(path)
                    if path not in py_files:
                        py_files[path] = mtime
                        changed = True
                    elif mtime != py_files[path]:
                        py_files[path] = mtime
                        changed = True
            if changed:
                time.sleep(0.3)  # Debounce
                run_tests()
                # Refresh all mtimes after test run
                for path in py_files:
                    if os.path.exists(path):
                        py_files[path] = os.path.getmtime(path)
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    if "--watch" in sys.argv or "-w" in sys.argv:
        watch()
    else:
        ok = run_tests()
        sys.exit(0 if ok else 1)
