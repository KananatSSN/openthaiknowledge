"""ข้อ 9 — 8 and 1/5. The answer is the option number.

``check`` compares the masses; o lists the options."""
from fractions import Fraction

PARAMS = {'o': [(41, 5), (39, 5), (4, 1), (19, 5), (3, 5)]}
ANSWER = 2
VARIANTS = [{'o': [(39, 5), (4, 1), (19, 5), (3, 5), (41, 5)]}]


def solve(o=[(41, 5), (39, 5), (4, 1), (19, 5), (3, 5)]):
    x = [Fraction(m, 5) for m in (20, 4, 40, 1)]
    return [Fraction(*p) for p in o].index(max(x) - min(x)) + 1


def check(o=[(41, 5), (39, 5), (4, 1), (19, 5), (3, 5)]):
    return next(k for k, (a, b) in enumerate(o, 1) if 5 * a == (40 - 1) * b)

