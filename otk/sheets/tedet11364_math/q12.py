"""ข้อ 12 — 800 − (520 + 120 − 80).

``check`` fills the four groups; b is the 10%."""
from fractions import Fraction

PARAMS = {'b': 10}
ANSWER = 240
VARIANTS = [{'b': 5}]


def solve(b=10):
    return Fraction(800 * (100 - (65 + 15 - b)), 100)


def check(b=10):
    both = Fraction(800 * b, 100)
    only_first, only_second = Fraction(800 * 65, 100) - both, Fraction(800 * 15, 100) - both
    return 800 - both - only_first - only_second

