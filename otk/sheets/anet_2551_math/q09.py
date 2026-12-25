"""ข้อ 9 — y ≠ 1 in r and y ≠ 0 in s, and every other y is reached. (½, 2) holds 1, so it is not a subset.

``b`` is the 1 of y − 1. The answer lists the intervals that are not subsets. ``check`` finds an x for each y in eighths."""
from fractions import Fraction

PARAMS = {'b': 1}
ANSWER = (3,)
VARIANTS = [{'b': 0}, {'b': -1}, {'b': 3}]
FAR = 50
INTERVALS = ((-FAR, -1), (-2, Fraction(-1, 2)), (Fraction(1, 2), 2), (1, FAR))


def solve(b):
    return tuple(i for i, (p, q) in enumerate(INTERVALS, 1) if p < 0 < q or p < b < q)


def check(b):
    def reached(y):
        if y == b or y == 0:
            return False                                  # 0 = 1 in r, or 0 = (y + 1)² = 1 in s
        x, w = 2 + 1 / (y - b), (y + 1) ** 2 / (y * y)
        return (x - 2) * (y - b) == 1 and w * y * y == (y + 1) ** 2
    Y = [Fraction(k, 8) for k in range(-8 * FAR, 8 * FAR + 1)]
    return tuple(i for i, (p, q) in enumerate(INTERVALS, 1) if not all(reached(y) for y in Y if p < y < q))
