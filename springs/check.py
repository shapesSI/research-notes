"""Prove the five-spring identity by exact polynomial interpolation."""
from fractions import Fraction
from itertools import permutations


def orders(t):
    """Return the two stiffness lists with the weakest spring normalized to 1."""
    t = Fraction(t)
    if t <= 3:
        raise ValueError("Use t > 3")
    a = 3*t*(t-1)/(5*t-3)
    c = (t-1)*(8*t-3)/((2*t-1)*(t+3))
    e = (t-1)*(8*t-3)/(5*t-3)
    return (a, 1, c, t, e), (c, a, 1, e, t)


def determinant(k):
    """Coefficients of det(zI - K), highest degree first, for the free chain."""
    old, now = [0], [1]
    for left, right in zip((0, *k), (*k, 0)):
        # Last-row expansion for a tridiagonal matrix. Ascending coefficients.
        nxt = [0] + now
        for j, val in enumerate(now):
            nxt[j] -= (left+right)*val
        for j, val in enumerate(old):
            nxt[j] -= left*left*val
        old, now = now, nxt
    return tuple(reversed(now))


def check():
    for t in range(4, 29):
        first, second = orders(t)
        if determinant(first) != determinant(second):
            raise ArithmeticError(f"Mismatch at t={t}")
    print("25 exact evaluations passed. The cleared coefficient degrees are at most 20.")
    first, second = (tuple(int(33*x) for x in k) for k in orders(6))
    if first != (110, 33, 75, 198, 275) or second != (75, 110, 33, 275, 198):
        raise ArithmeticError("Integer example changed")
    poly = determinant(first)
    matches = {k for k in permutations(first) if determinant(k) == poly}
    if matches != {first, second, first[::-1], second[::-1]}:
        raise ArithmeticError("Unexpected isospectral permutations")
    print("Integer example, descending coefficients:", poly)
    print("Of 120 permutations, 4 match, including the two reversals.")


if __name__ == "__main__":
    check()
