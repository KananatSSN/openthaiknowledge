"""ข้อ 14 — 325 ml each. The answer is the option number.

``check`` adds the three drinks; o is in millilitres."""
from fractions import Fraction

PARAMS = {'o': [1050, 1925, 19025, 2275, 22075]}
ANSWER = 4
VARIANTS = [{'o': [1925, 19025, 2275, 22075, 1050]}]


def solve(o=[1050, 1925, 19025, 2275, 22075]):
    return o.index(7 * 150 * (Fraction(2, 3) + 1 + Fraction(1, 2))) + 1


def check(o=[1050, 1925, 19025, 2275, 22075]):
    mango, soda, pineapple = 7 * 100, 7 * 150, 7 * 75
    return next(k for k, x in enumerate(o, 1) if x == mango + soda + pineapple)

