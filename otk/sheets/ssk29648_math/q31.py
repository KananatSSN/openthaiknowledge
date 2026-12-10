"""ข้อ 1.31 — with the right angle, A + B + C = 270 in the ratio 3 : 5 : 10: 45°, 75°, 150°, so the gap is 105°.

The answer is the largest minus the smallest. ``check`` tries the unit angle."""

from fractions import Fraction

PARAMS = {'r': (3, 5, 10), 'right': 90}
ANSWER = 105
VARIANTS = [{'r': (2, 5, 8)}, {'right': 108}, {'r': (1, 2, 6)}]


def solve(r=(3, 5, 10), right=90):
    k = Fraction(360 - right, sum(r))
    v = k * (max(r) - min(r))
    return int(v) if v.denominator == 1 else float(v)


def check(r=(3, 5, 10), right=90):
    for i in range(1, 3600):
        k = Fraction(i, 10)
        if k * sum(r) + right == 360:
            v = k * (max(r) - min(r))
            return int(v) if v.denominator == 1 else float(v)
    return None
