"""ข้อ 26 — 60 + 90 + 108 + 120 = 378. The answer is the option number.

``check`` adds the angles; o lists the options."""
from fractions import Fraction

PARAMS = {'o': ((4, 4, 4, 4), (4, 8, 8), (3, 4, 5, 6), (3, 3, 3, 3, 6), (6, 6, 6))}
ANSWER = 3
VARIANTS = [{'o': ((4, 4, 4, 4), (4, 8, 8), (3, 4, 4, 6), (3, 3, 3, 3, 6), (5, 5, 5))}]


def solve(o=((4, 4, 4, 4), (4, 8, 8), (3, 4, 5, 6), (3, 3, 3, 3, 6), (6, 6, 6))):
    return next(k for k, t in enumerate(o, 1) if sum(180 - Fraction(360, n) for n in t) != 360)


def check(o=((4, 4, 4, 4), (4, 8, 8), (3, 4, 5, 6), (3, 3, 3, 3, 6), (6, 6, 6))):
    bad = [k for k, t in enumerate(o, 1) if abs(sum(Fraction(n - 2, 2 * n) for n in t) - 1) > 0]
    return bad[0] if len(bad) == 1 else None

