"""ข้อ 6 — 4 km at 6 km/h takes 2/3 h; (4 + d)/(2/3 + d/10) = 9 gives d = 20 km.

The answer is d. ``check`` tries distances in quarter kilometres."""

from fractions import Fraction

PARAMS = {'d1': 4, 'v1': 6, 'v2': 10, 'avg': 9}
ANSWER = 20
VARIANTS = [{'d1': 2}, {'v2': 12}, {'d1': 6}]


def solve(d1=4, v1=6, v2=10, avg=9):
    t1 = Fraction(d1, v1)
    d = (avg * t1 - d1) / (1 - Fraction(avg, v2))
    return int(d) if d.denominator == 1 else float(d)


def check(d1=4, v1=6, v2=10, avg=9):
    for k in range(1, 4000):
        d = Fraction(k, 4)
        if (d1 + d) / (Fraction(d1, v1) + d / v2) == avg:
            return int(d) if d.denominator == 1 else float(d)
    return None
