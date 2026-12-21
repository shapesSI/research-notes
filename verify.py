"""Reproduce the public evidence. Default checks are offline and use Python 3.9+."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def run(command):
    subprocess.run(command, check=True, cwd=ROOT, timeout=240)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lean', action='store_true', help='also check the Lean proofs with Lean 4.24.0')
    parser.add_argument('--live', action='store_true', help='compare the snapshot with NASA/IPAC')
    parser.add_argument('--extended', action='store_true', help='include regression checks from the earlier edition')
    opts = parser.parse_args()
    if sys.version_info < (3,9):
        parser.error('Python 3.9 or newer is required')
    python = [sys.executable, '-E', '-s', '-B']
    for path in ('gaia/check.py', 'gaia/impact.py', 'springs/check.py'):
        print(f'\n[{path}]', flush=True)
        args = ['--live'] if opts.live and path.startswith('gaia/') else []
        run(python + [path, *args])
    if opts.extended:
        print('\n[previous edition regression checks]', flush=True)
        run(python + ['tests/legacy/cylinder/check.py'])
        run(python + ['tests/legacy/queens/check.py', '--extended'])
        run(python + ['tests/legacy/cylinder/squares/check.py'])
    if opts.lean:
        version = subprocess.check_output(['lean', '--version'], text=True, cwd=ROOT, timeout=60)
        if 'version 4.24.0,' not in version:
            parser.error('Please use Lean 4.24.0')
        print('\n[Lean 4.24.0]', flush=True)
        for path in ('gaia/Row.lean', 'gaia/Orbit.lean', 'tests/legacy/cylinder/NineBoards.lean'):
            print(path, flush=True)
            run(['lean', '-j1', '-M512', path])
    print('\nAll requested checks passed.')


if __name__ == '__main__':
    main()
