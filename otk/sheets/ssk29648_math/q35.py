"""ข้อ 1.35 — ducks were 20.7% of 1000 = 207 in 2565 and 35% of 700 = 245 in 2566: 38 apart.

The answer is the difference. Percentages are in tenths. ``check`` counts animals."""

from fractions import Fraction

PARAMS = {'n': 1000, 'y1': (398, 395), 'y2': (412, 238), 'drop': 30}
ANSWER = 38
VARIANTS = [{'drop': 20}, {'y2': (412, 288)}, {'n': 2000}]


def solve(n=1000, y1=(398, 395), y2=(412, 238), drop=30):
    d1 = Fraction(n * (1000 - sum(y1)), 1000)
    n2 = Fraction(n * (100 - drop), 100)
    d2 = n2 * (1000 - sum(y2)) / 1000
    v = abs(d2 - d1)
    return int(v) if v.denominator == 1 else float(v)


def check(n=1000, y1=(398, 395), y2=(412, 238), drop=30):
    n2 = n - n * drop / 100
    d1 = n - n * y1[0] / 1000 - n * y1[1] / 1000
    d2 = n2 - n2 * y2[0] / 1000 - n2 * y2[1] / 1000
    v = abs(d2 - d1)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
