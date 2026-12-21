"""Verify the two additional square counts by independent algorithms."""
from pathlib import Path
from middle import independent_count
from verify import count, brute


def check():
    for n in range(1, 5):
        if not count(n) == independent_count(n) == brute(n):
            raise ValueError("Small-board enumeration failed")
    lines = Path(__file__).with_name("extension.txt").read_text().splitlines()
    expected = dict(tuple(map(int, line.split())) for line in lines if line.strip())
    if set(expected) != {19, 20}:
        raise ValueError("Expected sizes 19 and 20")
    for n in (19, 20):
        if not count(n) == independent_count(n) == expected[n]:
            raise ValueError(f"Mismatch at n={n}")
        print(n, expected[n])


if __name__ == "__main__":
    check()
