"""ข้อ 6 — the determinant x²(x − 1) + x(x − 4) = x(x² − 4) is 0 at x = 0 and 2.

``check`` tests whether one row is a multiple of the other."""
from fractions import Fraction as F

PARAMS = {'c': 4}
ANSWER = 0.4
VARIANTS = [{'c': 2}, {'c': 16}]


def solve(c=4):
    return F(sum(x * (x * x - c) == 0 for x in range(5)), 5)


def check(c=4):
    def singular(p, q):
        return any(all(s * a == t * b for a, b in zip(p, q)) for s in range(-20, 21) for t in range(-20, 21) if s or t)
    return F(sum(singular((x * x, x - c), (-x, x - 1)) for x in range(5)), 5)
