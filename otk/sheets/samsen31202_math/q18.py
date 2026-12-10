"""ข้อ 18 — 80 bottles of 450 mL is 36 L, and 60% of it is milk: 21.6 L.

The answer is litres of milk. ``check`` adds bottle by bottle."""

from fractions import Fraction

PARAMS = {'bottles': 80, 'ml': 450, 'milk': 60}
ANSWER = 21.6
VARIANTS = [{'milk': 50}, {'bottles': 100}, {'ml': 300, 'milk': 75}]
TOL = 1e-9


def solve(bottles=80, ml=450, milk=60):
    return float(Fraction(bottles * ml * milk, 100 * 1000))


def check(bottles=80, ml=450, milk=60):
    return sum(ml * milk / 100 for _ in range(bottles)) / 1000
