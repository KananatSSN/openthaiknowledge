"""ข้อ 9 — 200 km in 80 min use 10 litres.

``check`` drives minute by minute; t is the 80 min."""
from fractions import Fraction

PARAMS = {'t': 80}
ANSWER = 10
VARIANTS = [{'t': 120}]


def solve(t=80):
    return Fraction(50 * t, 20 * 20)


def check(t=80):
    fuel = Fraction(0)
    for _ in range(t):
        fuel += Fraction(50, 20) / 20
    return fuel

