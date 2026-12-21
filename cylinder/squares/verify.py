"""A212271, calculated using only Python 3's standard library.

Usage: python3 verify.py           # n = 1 through 20
       python3 verify.py 19 20     # just those two widths

A state is the set of sites still available in the next row. Group states
by the symmetries of the cylinder, keeping the total multiplicity of all
labeled choices. Each transition picks a subset of the available sites.
No wrap connects the bottom row back to the top row.
"""
from collections import Counter
from itertools import product
import sys


def count(n):
    if n < 1:
        raise ValueError("n must be positive")
    full = (1 << n) - 1
    orbit = {}
    representatives = []

    def new_state(mask):
        idx = len(representatives)
        representatives.append(mask)
        reflected = int(format(mask, f"0{n}b")[::-1], 2)
        for start in (mask, reflected):
            t = start
            for _ in range(n):
                orbit[t] = idx
                t = ((t << 1) & full) | (t >> (n - 1))
        return idx

    def transition(available):
        # Each distinct submask is one placement, even when another
        # placement blocks exactly the same squares in the next row.
        choices = Counter()
        pieces = available
        while True:
            left = ((pieces << 1) & full) | (pieces >> (n - 1))
            right = (pieces >> 1) | ((pieces & 1) << (n - 1))
            allowed = full ^ (left | right)
            j = orbit.get(allowed)
            if j is None:
                j = new_state(allowed)
            choices[j] += 1
            if not pieces:
                break
            pieces = (pieces - 1) & available
        assert sum(choices.values()) == 1 << bin(available).count("1")
        return tuple(choices.items())

    new_state(full)
    # The first row alone reaches every possible state because any row
    # pattern is legal on an otherwise empty board.
    transitions = [transition(full)]
    transitions.extend(transition(mask) for mask in representatives[1:])
    assert len(transitions) == len(representatives)
    # With zero rows to go, there is one completion from every state.
    ways = [1] * len(transitions)
    for _ in range(n):
        ways = [sum(mult * ways[j] for j, mult in choices)
                for choices in transitions]
    return ways[0]


def brute(n):
    """Direct square-by-square check, practical through n=4."""
    edges = [(r*n + c, (r+1)*n + (c+d) % n)
             for r in range(n-1) for c in range(n) for d in [-1, 1]]
    return sum(all(not (b[i] and b[j]) for i, j in edges)
               for b in product((0, 1), repeat=n*n))


if __name__ == '__main__':
    for size in map(int, sys.argv[1:]) if sys.argv[1:] else range(1, 21):
        answer = count(size)
        if size <= 4:
            assert answer == brute(size)
        print(size, answer, flush=True)
