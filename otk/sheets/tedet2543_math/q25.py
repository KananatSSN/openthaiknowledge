"""ข้อ 25 — Half of 1 + 5 and half of 3 + 7 out of 25.

``check`` adds the half rings; t lists the shaded rings on the left."""
from fractions import Fraction

PARAMS = {'t': (1, 3)}
ANSWER = 32
VARIANTS = [{'t': (1, 5)}]


def solve(t=(1, 3)):
    return Fraction(100 * sum(2 * k - 1 for k in t + (2, 4)), 2 * 25)


def check(t=(1, 3)):
    area = Fraction(0)
    for side in (t, (2, 4)):
        for k in side:
            area += Fraction(k * k - (k - 1) ** 2, 2)
    return area / 5 ** 2 * 100

