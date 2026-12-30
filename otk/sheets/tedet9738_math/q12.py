"""ข้อ 12 — A step is 3/10. The answer is the option number.

``check`` works in sixtieths."""
from fractions import Fraction

PARAMS = {'o': [(4, 7, 30), (4, 11, 30), (4, 2, 3), (5, 1, 12), (5, 5, 6)]}
ANSWER = 3
VARIANTS = [{'o': [(4, 11, 30), (4, 2, 3), (5, 1, 12), (5, 5, 6), (4, 7, 30)]}]


def solve(o=[(4, 7, 30), (4, 11, 30), (4, 2, 3), (5, 1, 12), (5, 5, 6)]):
    step = (Fraction(37, 6) - Fraction(61, 15)) / 7
    x = Fraction(61, 15) + 2 * step
    return [w + Fraction(a, b) for w, a, b in o].index(x) + 1


def check(o=[(4, 7, 30), (4, 11, 30), (4, 2, 3), (5, 1, 12), (5, 5, 6)]):
    low, high = 4 * 60 + 4, 6 * 60 + 10
    return next(k for k, (w, a, b) in enumerate(o, 1) if 7 * (60 * w + 60 // b * a - low) == 2 * (high - low))

