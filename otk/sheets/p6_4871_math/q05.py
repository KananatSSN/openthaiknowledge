"""ข้อ 5 — 13.5 × 3 = 40.5 cm (option 1).

The answer is the perimeter. The item asks for the way to compute it; the answer records the value of the keyed expression. ``check`` adds the sides."""

from fractions import Fraction

PARAMS = {'s': '13.5'}
ANSWER = 40.5
VARIANTS = [{'s': '9'}, {'s': '20.5'}, {'s': '7.25'}]
TOL = 1e-9


def solve(s='13.5'):
    v = 3 * Fraction(s)
    return int(v) if v.denominator == 1 else float(v)


def check(s='13.5'):
    return sum(float(Fraction(s)) for _ in range(3))
