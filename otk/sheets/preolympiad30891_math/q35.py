"""ข้อ 35 — −3x + 2 ≤ 5x − 3 means x ≥ 5/8, and only 2/5 is smaller.

px + q ≤ rx + s with p < r; the answer lists the options that fail. ``check`` substitutes each option."""
from fractions import Fraction

PARAMS = {'p': -3, 'q': 2, 'r': 5, 's': -3}
ANSWER = (Fraction(2, 5),)
VARIANTS = [{'q': 0}, {'s': -10}, {'p': -1, 'r': 1, 's': -5}]
OPTIONS = (Fraction(2, 5), Fraction(2), Fraction(5), Fraction(25, 2))


def solve(p=-3, q=2, r=5, s=-3):
    edge = Fraction(q - s, r - p)
    return tuple(x for x in OPTIONS if x < edge)


def check(p=-3, q=2, r=5, s=-3):
    return tuple(x for x in OPTIONS if not p * x + q <= r * x + s)
