"""ข้อ 6 — 189 minutes over 7 days: 27 minutes a day.

The answer is the mean. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'t': (20, 27, 35, 23, 29, 25, 30)}
ANSWER = 27
VARIANTS = [{'t': (20, 27, 35, 23, 29, 25, 37)}, {'t': (10, 20, 30)}, {'t': (5, 7)}]


def solve(t=(20, 27, 35, 23, 29, 25, 30)):
    v = Fraction(sum(t), len(t))
    return int(v) if v.denominator == 1 else float(v)


def check(t=(20, 27, 35, 23, 29, 25, 30)):
    s = 0.0
    for x in t:
        s += x
    v = s / len(t)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
