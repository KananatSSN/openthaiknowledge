"""ข้อ 13 — 74 of 400. The answer is the option number.

``check`` tests the options; o is in thousandths."""
from fractions import Fraction

PARAMS = {'o': [180, 185, 245, 285, 370]}
ANSWER = 2
VARIANTS = [{'o': [185, 245, 285, 370, 180]}]


def solve(o=[180, 185, 245, 285, 370]):
    return o.index(Fraction(400 - 97 - 91 - 138, 400) * 1000) + 1


def check(o=[180, 185, 245, 285, 370]):
    return next(k for k, x in enumerate(o, 1) if 97 + 91 + 138 + x * 400 / 1000 == 400)

