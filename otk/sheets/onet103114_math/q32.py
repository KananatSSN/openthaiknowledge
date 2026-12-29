"""ข้อ 32 — 25 + 20 − 15 = 30 households have one or both, so 5 of 35 have neither: 1/7.

``check`` lists the households."""
from fractions import Fraction

PARAMS = {'n': 35, 'pickup': 25, 'motor': 20, 'both': 15}
ANSWER = Fraction(1, 7)
VARIANTS = [{'n': 40}, {'both': 12}, {'n': 50, 'pickup': 18, 'motor': 22, 'both': 10}]


def solve(n=35, pickup=25, motor=20, both=15):
    return Fraction(n - pickup - motor + both, n)


def check(n=35, pickup=25, motor=20, both=15):
    houses = range(n)
    has_pickup = set(houses[:pickup])
    has_motor = set(houses[pickup - both:pickup - both + motor])
    assert len(has_pickup & has_motor) == both
    return Fraction(sum(h not in has_pickup and h not in has_motor for h in houses), n)
