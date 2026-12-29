"""ข้อ 18 — a₂² = 2 · 200 = 400, so a₂ = ±20 and the option is −20.

The answer is the option that fits. ``check`` tries the ratio a₂/a₁."""
from fractions import Fraction

PARAMS = {'first': 2, 'third': 200, 'options': (-20, -50, 60, 100)}
ANSWER = -20
VARIANTS = [{'third': 1250}, {'first': 18}]


def solve(first=2, third=200, options=(-20, -50, 60, 100)):
    return next(v for v in options if v * v == first * third)


def check(first=2, third=200, options=(-20, -50, 60, 100)):
    fits = [v for v in options if first * Fraction(v, first) ** 2 == third]
    return fits[0]
