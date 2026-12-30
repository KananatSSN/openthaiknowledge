"""ข้อ 13 — Twice 1 5/8 and 1/6. The answer is the option number.

``check`` works in 24ths; o is in twelfths of a metre."""
from fractions import Fraction

PARAMS = {'o': [25, 29, 37, 41, 43]}
ANSWER = 4
VARIANTS = [{'o': [29, 37, 41, 43, 25]}]


def solve(o=[25, 29, 37, 41, 43]):
    return o.index(12 * (2 * Fraction(13, 8) + Fraction(1, 6))) + 1


def check(o=[25, 29, 37, 41, 43]):
    wet, dry = 39, 4
    return next(k for k, x in enumerate(o, 1) if 2 * x == wet + dry + wet)

