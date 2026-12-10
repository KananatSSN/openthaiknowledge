"""ข้อ 10 — (1, −2) in x + ay = 3 gives a = −1, and in bx − y = 4 gives b = 2, so a − b = −3 (option 3).

The answer is a − b for the point and constants p, q. ``check`` tries integers a, b."""

from fractions import Fraction

PARAMS = {'pt': (1, -2), 'p': 3, 'q': 4}
ANSWER = -3
VARIANTS = [{'p': 5}, {'q': 8}, {'pt': (2, 1), 'p': 6, 'q': 5}]


def solve(pt=(1, -2), p=3, q=4):
    x, y = pt
    a = Fraction(p - x, y)
    b = Fraction(q + y, x)
    v = a - b
    return int(v) if v.denominator == 1 else float(v)


def check(pt=(1, -2), p=3, q=4):
    x, y = pt
    A = [a for a in range(-100, 101) if x + a * y == p]
    B = [b for b in range(-100, 101) if b * x - y == q]
    return A[0] - B[0]
