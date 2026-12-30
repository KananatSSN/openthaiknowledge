"""ข้อ 13 — 9 · 315 ml. The answer is the option number.

``check`` works with quarters of a glass; o is in millilitres."""
from fractions import Fraction

PARAMS = {'o': [1835, 2335, 2535, 2835, 3150]}
ANSWER = 4
VARIANTS = [{'o': [2335, 2535, 2835, 3150, 1835]}]


def solve(o=[1835, 2335, 2535, 2835, 3150]):
    return o.index(9 * 180 * (1 + Fraction(1, 4) + Fraction(1, 2))) + 1


def check(o=[1835, 2335, 2535, 2835, 3150]):
    quarters = 9 * (4 + 1 + 2)
    return next(k for k, x in enumerate(o, 1) if x == quarters * 45)

