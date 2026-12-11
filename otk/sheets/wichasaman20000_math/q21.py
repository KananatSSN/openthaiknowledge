"""ข้อ 21 — with n friends, 4950/(n − 2) − 4950/n = 100, so n(n − 2) = 99 and n = 11.

The answer is n. ``check`` tries every group size."""

import math
from fractions import Fraction

PARAMS = {'cost': 4950, 'absent': 2, 'extra': 100}
ANSWER = 11
VARIANTS = [{'cost': 3600, 'extra': 60}, {'absent': 3, 'cost': 6000, 'extra': 100}, {'cost': 1200, 'absent': 1, 'extra': 40}]


def solve(cost=4950, absent=2, extra=100):
    k = cost * absent / extra                        # n² − absent·n − k = 0
    return round((absent + math.sqrt(absent * absent + 4 * k)) / 2)


def check(cost=4950, absent=2, extra=100):
    hits = [n for n in range(absent + 1, 2000) if Fraction(cost, n - absent) - Fraction(cost, n) == extra]
    return hits[0] if len(hits) == 1 else None
