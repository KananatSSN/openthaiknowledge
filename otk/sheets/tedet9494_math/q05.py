"""ข้อ 5 — 15/40 + 22/40. The answer is the option number.

``check`` works in fortieths; o lists the fractions."""
from fractions import Fraction

PARAMS = {'o': [(11, 20), (17, 20), (33, 40), (37, 40), (39, 40)]}
ANSWER = 4
VARIANTS = [{'o': [(17, 20), (33, 40), (37, 40), (39, 40), (11, 20)]}]


def solve(o=[(11, 20), (17, 20), (33, 40), (37, 40), (39, 40)]):
    return [Fraction(*x) for x in o].index(Fraction(3, 8) + Fraction(11, 20)) + 1


def check(o=[(11, 20), (17, 20), (33, 40), (37, 40), (39, 40)]):
    return next(k for k, (a, b) in enumerate(o, 1) if a * 40 // b == 3 * 5 + 11 * 2)

