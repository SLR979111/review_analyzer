#!/usr/bin/env python3
"""Run all tests and report results.

Usage:
    py -3 run_tests.py              # run once
    py -3 run_tests.py --watch      # watch for changes and re-run
    py -3 run_tests.py --coverage   # run with coverage + HTML report
"""

import os
import subprocess
import sys
import time

BASE = os.path.dirname(os.path.abspath(__file__))


def run_tests() -> bool:
    """Run the full test suite. Returns True if all pass."""
    print('\n' + '=' * 60)
    print('  Running: py -3 -m unittest test_all -v')
    print('=' * 60 + '\n')

    result = subprocess.run(
        [sys.executable, '-m', 'unittest', 'test_all', '-v'],
        cwd=BASE,
    )
    return result.returncode == 0


def run_tests_with_coverage() -> bool:
    """Run the full test suite with coverage, generating terminal + HTML reports."""
    print('\n' + '=' * 60)
    print('  Running tests with coverage...')
    print('=' * 60 + '\n')

    result = subprocess.run(
        [
            sys.executable,
            '-m',
            'coverage',
            'run',
            '-m',
            'unittest',
            'test_all',
            '-v',
        ],
        cwd=BASE,
    )
    ok = result.returncode == 0

    print('\n' + '-' * 60)
    print('  Coverage Report')
    print('-' * 60)
    subprocess.run([sys.executable, '-m', 'coverage', 'report', '-m'], cwd=BASE)

    output_dir = os.path.join(BASE, 'output', 'coverage_html')
    print(f'\n  Generating HTML coverage → {output_dir}')
    subprocess.run(
        [sys.executable, '-m', 'coverage', 'html', '-d', output_dir],
        cwd=BASE,
    )
    return ok


def watch():
    """Watch .py files for changes and re-run tests."""
    print('Watching for changes... (Ctrl+C to stop)\n')

    # Record initial mtimes
    py_files: dict[str, float] = {}
    for f in os.listdir(BASE):
        if f.endswith('.py'):
            path = os.path.join(BASE, f)
            py_files[path] = os.path.getmtime(path)

    run_tests()

    try:
        while True:
            time.sleep(1)
            changed = False
            for f in os.listdir(BASE):
                if f.endswith('.py'):
                    path = os.path.join(BASE, f)
                    mtime = os.path.getmtime(path)
                    if path not in py_files or mtime != py_files[path]:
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
        print('\nStopped.')


if __name__ == '__main__':
    if '--watch' in sys.argv or '-w' in sys.argv:
        watch()
    elif '--coverage' in sys.argv:
        ok = run_tests_with_coverage()
        sys.exit(0 if ok else 1)
    else:
        ok = run_tests()
        sys.exit(0 if ok else 1)
