"""ข้อ 18 — the 12 with watches are 37.5%, so the class has 32 and 20 have none: 8 more without.

The answer is the difference. ``check`` tries class sizes."""

from fractions import Fraction

PARAMS = {'watch': 12, 'no_pct': (125, 2)}
ANSWER = 8
VARIANTS = [{'watch': 24}, {'no_pct': (75, 1)}, {'watch': 9, 'no_pct': (55, 1)}]


def solve(watch=12, no_pct=(125, 2)):
    p = Fraction(*no_pct) / 100
    n = watch / (1 - p)
    v = n * p - watch
    return int(v) if v.denominator == 1 else float(v)


def check(watch=12, no_pct=(125, 2)):
    for n in range(watch + 1, 10 ** 4):
        if Fraction(n - watch, n) * 100 == Fraction(*no_pct):
            return abs(n - 2 * watch)
    return None
