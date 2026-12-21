"""Meet at the middle of an odd-width board. For even widths, split
into two equivalent checkerboard colors. Exact, no dependencies.
"""
from sys import argv


def independent_count(n):
    # In either color of an even board, write the column index in row r
    # as r + 2*j + color modulo n. The preceding row's indices j and j+1
    # attack that square. On odd boards use ordinary columns.
    w = n if n % 2 else n // 2
    full = (1 << w) - 1
    def free(x):
        left = ((x << 1) & full) | (x >> (w-1))
        right = x if n % 2 == 0 else ((x & 1) << (w-1)) | (x >> 1)
        return full ^ (left | right)

    masks = [free(x) for x in range(1 << w)]
    ways = [1] * (1 << w)
    for _ in range(n//2 if n%2 else n-1):
        # Replace each entry by the sum of the old entries on all its subsets.
        for bit in range(w):
            step = 1 << bit
            for start in range(step, 1 << w, 2*step):
                for t in range(start, start+step):
                    ways[t] += ways[t-step]
        ways = [ways[m] for m in masks]
    if n%2:
        # Fix the central row and independently choose its upper and lower halves.
        return sum(v*v for v in ways)
    return sum(ways)**2


if __name__ == '__main__':
    for n in (map(int,argv[1:]) if argv[1:] else range(1,21)):
        print(n, independent_count(n), flush=True)
