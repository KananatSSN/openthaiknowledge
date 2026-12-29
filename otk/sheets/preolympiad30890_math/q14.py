"""ข้อ 14 — 3ˣ(3 + 9 + 27) = 39·3ˣ = 13·3⁻², so 3ˣ⁺¹ = 3⁻² and x = −3.

The right side is 13 × 3ᵉ. ``check`` tries integers."""
from fractions import Fraction

PARAMS = {'e': -2}
ANSWER = -3
VARIANTS = [{'e': 3}, {'e': 0}, {'e': -5}]


def solve(e=-2):
    return e - 1


def check(e=-2):
    t = Fraction(3)
    return next(x for x in range(-20, 21) if t ** (1 + x) + t ** (2 + x) + t ** (3 + x) == 13 * t ** e)
