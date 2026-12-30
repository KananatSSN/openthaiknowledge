"""ข้อ 6 — 3.05 h at 60 km/h.

``check`` changes hours into minutes; a is 100 times the first time."""
from fractions import Fraction

PARAMS = {'a': 75}
ANSWER = 183
VARIANTS = [{'a': 80}]


def solve(a=75):
    return Fraction(a + 90 + 60 + 80, 100) * 60


def check(a=75):
    # 60 km/h is one kilometre a minute
    return sum(Fraction(x * 60, 100) for x in (a, 90, 60, 80))

