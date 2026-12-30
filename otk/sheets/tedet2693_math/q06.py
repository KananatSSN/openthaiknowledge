"""ข้อ 6 — 52/5 ÷ 4 = 13/5. The answer is the option number.

``check`` multiplies every option by 4; o lists whole number, numerator and denominator."""
from fractions import Fraction

PARAMS = {'o': ((1, 1, 5), (2, 2, 4), (2, 3, 4), (2, 3, 5), (3, 1, 5))}
ANSWER = 4
VARIANTS = [{'o': ((1, 1, 5), (2, 3, 5), (2, 3, 4), (2, 2, 4), (3, 1, 5))}]


def solve(o=((1, 1, 5), (2, 2, 4), (2, 3, 4), (2, 3, 5), (3, 1, 5))):
    return [a + Fraction(b, c) for a, b, c in o].index(Fraction(52, 5) / 4) + 1


def check(o=((1, 1, 5), (2, 2, 4), (2, 3, 4), (2, 3, 5), (3, 1, 5))):
    return next(k for k, (a, b, c) in enumerate(o, 1) if 4 * (a * c + b) * 5 == 52 * c)

