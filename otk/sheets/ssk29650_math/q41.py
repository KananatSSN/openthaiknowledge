"""ข้อ 2.6 — 1 − 7/12 − 2/5 = 1/60 of the land is 2 rai: 120 rai.

The answer is the land. ``check`` tries sizes."""

from fractions import Fraction

PARAMS = {'a': (7, 12), 'b': (2, 5), 'rest': 2}
ANSWER = 120
VARIANTS = [{'rest': 3}, {'b': (1, 3)}, {'a': (1, 2), 'b': (1, 3)}]


def solve(a=(7, 12), b=(2, 5), rest=2):
    v = rest / (1 - Fraction(*a) - Fraction(*b))
    return int(v) if v.denominator == 1 else float(v)


def check(a=(7, 12), b=(2, 5), rest=2):
    return next((x for x in range(1, 10 ** 5) if x - Fraction(x * a[0], a[1]) - Fraction(x * b[0], b[1]) == rest), None)
