"""ข้อ 1 — 0.26 = 13/50 in lowest terms. The answer is the option number.

``check`` works in hundredths; o lists the fractions."""
from fractions import Fraction

PARAMS = {'o': [(1, 4), (13, 50), (26, 50), (13, 100), (26, 100)]}
ANSWER = 2
VARIANTS = [{'o': [(13, 50), (26, 50), (13, 100), (26, 100), (1, 4)]}]


def solve(o=[(1, 4), (13, 50), (26, 50), (13, 100), (26, 100)]):
    x = Fraction(2, 10) + Fraction(6, 100)
    return [tuple(p) for p in o].index((x.numerator, x.denominator)) + 1


def check(o=[(1, 4), (13, 50), (26, 50), (13, 100), (26, 100)]):
    return next(k for k, (a, b) in enumerate(o, 1) if 100 * a == 26 * b and all(a % d or b % d for d in range(2, a + 1)))

