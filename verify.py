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
    parser.add_argument('--extended', action='store_true', help='enumerate more queen boards and both square counts')
    opts = parser.parse_args()
    if sys.version_info < (3,9):
        parser.error('Python 3.9 or newer is required')
    python = [sys.executable, '-E', '-s', '-B']
    for folder in ('springs', 'cylinder', 'queens', 'gaia'):
        print(f'\n[{folder}]', flush=True)
        args = []
        if opts.live and folder == 'gaia':
            args.append('--live')
        if opts.extended and folder == 'queens':
            args.append('--extended')
        run(python + [f'{folder}/check.py', *args])
    if opts.extended:
        print('\n[additional square counts]', flush=True)
        run(python + ['cylinder/squares/check.py'])
    if opts.lean:
        version = subprocess.check_output(['lean', '--version'], text=True, cwd=ROOT, timeout=60)
        if 'version 4.24.0,' not in version:
            parser.error('Please use Lean 4.24.0')
        print('\n[Lean 4.24.0]', flush=True)
        for path in ('cylinder/NineBoards.lean', 'gaia/Row.lean', 'gaia/Orbit.lean'):
            print(path, flush=True)
            run(['lean', '-j1', '-M512', path])
    print('\nAll requested checks passed.')


if __name__ == '__main__':
    main()
