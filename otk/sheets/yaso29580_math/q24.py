"""ข้อ 1.24 — y = 0.01x² − x + 35 has its axis at x = 50 and minimum 25 − 50 + 35 = 10 (option 1).

The answer is (minimum, axis) for 0.01x² − x + c. ``check`` scans x."""

from fractions import Fraction

PARAMS = {'c': 35}
ANSWER = (10, 50)
VARIANTS = [{'c': 40}, {'c': 25}, {'c': 50}]


def solve(c=35):
    h = Fraction(50)
    v = Fraction(1, 100) * h * h - h + c
    return (int(v) if v.denominator == 1 else float(v), 50)


def check(c=35):
    best = min((x * x / 100 - x + c, x) for x in range(-1000, 1001))
    return (round(best[0], 9) if best[0] != int(best[0]) else int(best[0]), best[1])
