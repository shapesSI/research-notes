"""List orders with matching frequencies, treating a reversal as the same order."""
import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import permutations
from math import factorial

from check import determinant


def matching_orders(strengths):
    """Group distinct arrangements by exact characteristic polynomial."""
    values = tuple(sorted(map(Fraction, strengths)))
    if not 3 <= len(values) <= 7 or len(set(values)) != len(values) or min(values) <= 0:
        raise ValueError("Give 3 to 7 distinct positive spring strengths.")
    groups = defaultdict(list)
    for order in permutations(values):
        if order < order[::-1]:
            groups[determinant(order)].append(order)
    return len(groups), [orders for orders in groups.values() if len(orders) > 1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("strengths", nargs="+", help="positive integers, decimals or fractions such as 2/3")
    args = parser.parse_args()
    try:
        total, matches = matching_orders(args.strengths)
    except (ValueError, ZeroDivisionError) as exc:
        parser.error(str(exc))
    print(f"{factorial(len(args.strengths))//2} orders up to reversal, {total} distinct spectra")
    if not matches:
        print("No match beyond reversal.")
    for group in matches:
        print("Matching orders:")
        for order in group:
            print("  " + " ".join(map(str, order)))


if __name__ == "__main__":
    main()
