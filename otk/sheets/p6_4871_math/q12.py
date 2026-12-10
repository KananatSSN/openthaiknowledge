"""ข้อ 12 — 14.5 × 5 = 72.5 cm (option 2).

The answer is the perimeter of a regular n-gon. The item asks for the way to compute it; the answer records the value of the keyed expression. ``check`` adds the sides."""

from fractions import Fraction

PARAMS = {'s': '14.5', 'n': 5}
ANSWER = 72.5
VARIANTS = [{'n': 6}, {'s': '9.5'}, {'s': '3.25', 'n': 8}]
TOL = 1e-9


def solve(s='14.5', n=5):
    v = n * Fraction(s)
    return int(v) if v.denominator == 1 else float(v)


def check(s='14.5', n=5):
    return sum(float(Fraction(s)) for _ in range(n))
