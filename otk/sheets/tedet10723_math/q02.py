"""ข้อ 2 — 120 points for 20 pupils.

``check`` lists the marks; t is the number of dots over 10."""
from fractions import Fraction
from statistics import mean

PARAMS = {'t': 1}
ANSWER = 6
VARIANTS = [{'t': 6}]


def solve(t=1):
    return Fraction(110 + 10 * t, 19 + t)


def check(t=1):
    dots = {2: 2, 3: 1, 4: 2, 5: 3, 6: 3, 7: 4, 8: 2, 9: 2, 10: t}
    return mean([k for k, n in dots.items() for _ in range(n)])

