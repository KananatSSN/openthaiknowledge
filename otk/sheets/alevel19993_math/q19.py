"""ข้อ 19 — The classes hold 5, x − 5, 15 − x and 5; the mean 74.5 is the middle, so x = 10 and the class has 5 people.

``check`` tries every x."""
from fractions import Fraction

PARAMS = {'mean': 74.5, 'first': 5, 'third': 15, 'total': 20}
ANSWER = 5
VARIANTS = [{'mean': 73.8}, {'first': 6, 'mean': 73.8}, {'third': 16, 'mean': 74.5}]


def solve(mean=74.5, first=5, third=15, total=20):
    # Σ(total − cumulative) counts the classes above the first: mean = 64 + 7·Σ/total
    above = (mean - 64) / 7 * total
    x = (total - first) + total + (total - third) - above
    return x - first


def check(mean=74.5, first=5, third=15, total=20):
    for x in range(first, third + 1):
        f = (first, x - first, third - x, total - third)
        if Fraction(sum(m * n for m, n in zip((64, 71, 78, 85), f)), total) == Fraction(str(mean)):
            return x - first
