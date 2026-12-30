"""ข้อ 14 — 12.01 + 31.96. The answer is the option number.

``check`` works in hundredths; o is in hundredths."""
from fractions import Fraction

PARAMS = {'o': [2799, 3098, 4299, 4397, 5098]}
ANSWER = 4
VARIANTS = [{'o': [3098, 4299, 4397, 5098, 2799]}]


def solve(o=[2799, 3098, 4299, 4397, 5098]):
    mass = 12 + Fraction(1, 100) + 2 * (15 + Fraction(49, 50))
    return o.index(100 * mass) + 1


def check(o=[2799, 3098, 4299, 4397, 5098]):
    return next(k for k, x in enumerate(o, 1) if x == 1201 + 1598 + 1598)

