"""ข้อ 33 — x − 3y = −1 and 5y − 3x = 3 give x = −1, y = 0.

``check`` tries quarters."""
from fractions import Fraction as F

PARAMS = {'p': -1, 'q': 3}
ANSWER = 1.45
VARIANTS = [{'p': 1}, {'q': 7}]


def solve(p=-1, q=3):
    # substitute x = 3y + p in 5y − 3x = q
    y = F(q + 3 * p, -4)
    return 4 * y + p + F(245, 100)


def check(p=-1, q=3):
    out, = [F(i + j, 4) for i in range(-60, 61) for j in range(-60, 61)
            if F(i, 4) - 3 * F(j, 4) == p and 5 * F(j, 4) - 3 * F(i, 4) == q]
    return out + F(49, 20)
