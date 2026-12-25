"""ข้อ 33 — f(1) = ½ from the first rule, and the second adds ∫₁² (x − 1) dx = ½, so f(2) = 1.

The rules are f′ = x before ``at`` and f′ = x − s after it; the value is taken at ``to``. ``check`` adds midpoint strips,
exact on straight pieces."""
from fractions import Fraction

PARAMS = {'at': 1, 's': 1, 'to': 2}
ANSWER = 1
VARIANTS = [{'to': 4}, {'s': 3}, {'at': 2, 's': -1, 'to': 5}]


def solve(at, s, to):
    return Fraction(to * to, 2) - s * (to - at)


def check(at, s, to):
    h = Fraction(1, 20)
    total, x = Fraction(0), Fraction(0)
    while x < to:
        mid = x + h / 2
        total += h * (mid if mid < at else mid - s)
        x += h
    return total
