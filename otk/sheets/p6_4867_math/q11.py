"""ข้อ 11 — boys : girls = 18 : 13 differ by 5 parts = 120, so one part is 24 and there are 13·24 = 312 girls (option 4).

The answer is the girls for ratio b : g and difference d. ``check`` tries girl counts."""

from fractions import Fraction

PARAMS = {'b': 18, 'g': 13, 'd': 120}
ANSWER = 312
VARIANTS = [{'d': 60}, {'b': 7, 'g': 5, 'd': 40}, {'b': 9, 'g': 4, 'd': 100}]


def solve(b=18, g=13, d=120):
    v = Fraction(g * d, b - g)
    return int(v) if v.denominator == 1 else float(v)


def check(b=18, g=13, d=120):
    for G in range(1, 100000):
        B = G + d
        if B * g == G * b:
            return G
    return None
