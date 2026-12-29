"""ข้อ 22 — x = 3,000 − 840 − 750 − 810 = 600 glasses, which is 20% of 3,000.

``check`` adds the shares of the other drinks."""
from fractions import Fraction

PARAMS = {'total': 3000, 'others': (840, 750, 810)}
ANSWER = 20
VARIANTS = [{'total': 3200}, {'others': (840, 750, 1110)}, {'total': 5000, 'others': (2000, 1500, 250)}]


def solve(total=3000, others=(840, 750, 810)):
    return Fraction(100 * (total - sum(others)), total)


def check(total=3000, others=(840, 750, 810)):
    return 100 - sum(Fraction(100 * n, total) for n in others)
