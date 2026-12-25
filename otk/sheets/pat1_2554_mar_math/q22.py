"""ข้อ 22 — for 5 different bags all given out: 12·30 + 4·60 = 600 ways, and in 3·30 = 90 Somchai's family gets none: 0.15.

The stem does not say that the bags differ; equal bags would give 3/16, which is not offered. ``check`` lists the ways."""
from fractions import Fraction
from itertools import product
from math import comb

PARAMS = {'bags': 5, 'families': 4, 'most': 2}
ANSWER = Fraction(3, 20)
VARIANTS = [{'bags': 4}, {'bags': 4, 'families': 3}, {'most': 3}]


def solve(bags, families, most):
    def ways(left, who):
        if who == 0:
            return left == 0
        return sum(comb(left, k) * ways(left - k, who - 1) for k in range(min(left, most) + 1))
    return Fraction(ways(bags, families - 1), ways(bags, families))


def check(bags, families, most):
    good = [w for w in product(range(families), repeat=bags) if max(map(w.count, range(families))) <= most]
    return Fraction(sum(0 not in w for w in good), len(good))
