"""Rebuild the 512-state certificate from the board rules. No third-party packages."""
from pathlib import Path
import csv

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / name).open(newline="", encoding="utf-8") as f:
        return list(csv.reader(f))


def check():
    """Count every possible final row and verify a repeated state modulo 64."""
    data = read("row-vectors.csv")[1:]
    rows = [tuple((mask >> j) & 1 for j in range(9)) for mask in range(512)]
    prior = [[i for i, a in enumerate(rows)
              if not any(b[j] and (a[j-1] or a[(j+1) % 9]) for j in range(9))]
             for b in rows]
    if len(data) != 512 or [r[0] for r in data] != ["".join(map(str,r)) for r in rows]:
        raise ValueError("Final-row labels disagree")
    totals = {int(h):int(r) for h,r in read("totals.csv")[1:]}
    signs = [(-1)**sum(r) for r in rows]
    v = [1]*512
    signed = signs.copy()
    states = {}
    for h in range(1,25):
        states[h] = [x % 64 for x in v]
        total = sum(v)
        if states[h] != [int(r[h]) for r in data] or total % 64 != totals[h]:
            raise ValueError(f"Saved data mismatch at height {h}")
        expected = 0 if h % 3 == 1 else 2**((h+2)//3)
        if sum(signed) != expected:
            raise ValueError("Signed count disagrees with Theorem 7")
        if h in [15,16,17,22,23,24]:
            print(h, "rows, total", total, "mod 64 =", total%64, "signed =", sum(signed))
        v = [sum(v[i] for i in indices) for indices in prior]
        signed = [s*sum(signed[i] for i in indices) for s, indices in zip(signs,prior)]
    if states[22] != states[24] or any(totals[h] != 32 for h in range(16,25)):
        raise ValueError("Certificate failed")
    if totals[15] == 32:
        raise ValueError("Threshold is not sharp")
    print("All 512 entries agree modulo 64 at heights 22 and 24. Last exception = 15.")


if __name__ == "__main__":
    check()
