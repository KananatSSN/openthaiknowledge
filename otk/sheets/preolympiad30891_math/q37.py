"""ข้อ 37 — −10x/11 ≤ −5 means x ≥ 5.5, so only 6 works.

−px/q ≤ −r; the answer lists the options that satisfy it. ``check`` substitutes."""
from fractions import Fraction

PARAMS = {'p': 10, 'q': 11, 'r': 5}
ANSWER = (6,)
VARIANTS = [{'r': 1}, {'p': 11}, {'p': 5, 'q': 4, 'r': 1}]
OPTIONS = (Fraction(5), Fraction(6), Fraction(10, 11), Fraction(11, 10))


def solve(p=10, q=11, r=5):
    return tuple(x for x in OPTIONS if x >= Fraction(q * r, p))


def check(p=10, q=11, r=5):
    return tuple(x for x in OPTIONS if -p * x / q <= -r)
