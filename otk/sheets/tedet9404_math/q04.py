"""ข้อ 4 — 3/10 is 72/240. The answer is the option number.

``check`` widens both fractions; o lists the numerators and the denominator."""
from fractions import Fraction

PARAMS = {'o': [(24, 15, 80), (48, 30, 160), (62, 45, 240), (96, 60, 320), (144, 90, 480)]}
ANSWER = 3
VARIANTS = [{'o': [(48, 30, 160), (62, 45, 240), (96, 60, 320), (144, 90, 480), (24, 15, 80)]}]


def solve(o=[(24, 15, 80), (48, 30, 160), (62, 45, 240), (96, 60, 320), (144, 90, 480)]):
    return next(k for k, (a, b, c) in enumerate(o, 1) if (Fraction(a, c), Fraction(b, c)) != (Fraction(3, 10), Fraction(3, 16)))


def check(o=[(24, 15, 80), (48, 30, 160), (62, 45, 240), (96, 60, 320), (144, 90, 480)]):
    return next(k for k, (a, b, c) in enumerate(o, 1) if a != 3 * (c // 10) or b != 3 * (c // 16))

