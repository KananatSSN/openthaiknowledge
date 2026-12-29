"""ข้อ 24 — One slip from the 4 below 5 and one from the other 6: 4 · 6/45 = 8/15.

``check`` adds the two orders of drawing."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'slips': 10, 'below': 5}
ANSWER = 8 / 15
VARIANTS = [{'below': 4}, {'slips': 12}]


def solve(slips=10, below=5):
    pairs = list(combinations(range(1, slips + 1), 2))
    return sum((a < below) != (b < below) for a, b in pairs) / len(pairs)


def check(slips=10, below=5):
    low = below - 1
    high = slips - low
    return float(Fraction(low, slips) * Fraction(high, slips - 1) + Fraction(high, slips) * Fraction(low, slips - 1))
