"""ข้อ 8 — 30 g of salt in 250 g.

``check`` keeps the salt; w is the 50 g of water."""
from fractions import Fraction

PARAMS = {'w': 50}
ANSWER = 12
VARIANTS = [{'w': 100}]


def solve(w=50):
    return Fraction(15 * 200, 200 + w)


def check(w=50):
    salt = 200 * 15 // 100
    return next(p for p in range(1, 101) if p * (200 + w) == 100 * salt)

