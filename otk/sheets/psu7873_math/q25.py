"""ข้อ 25 — counting six-roll sequences with a run of at least four sixes gives probability p/q with p + q = 487.

The answer is p + q. ``solve`` counts by a run-length recursion; ``check`` lists every outcome."""

from fractions import Fraction

PARAMS = {'n': 6, 'run': 4}
ANSWER = 487
VARIANTS = [{'run': 3}, {'n': 5}, {'n': 7, 'run': 5}]


def solve(n=6, run=4):
    from functools import lru_cache

    @lru_cache(maxsize=None)
    def no_run(left, cur):                         # ways with no run reaching ``run``
        if cur >= run:
            return 0
        if left == 0:
            return 1
        return 5 * no_run(left - 1, 0) + no_run(left - 1, cur + 1)

    p = Fraction(6 ** n - no_run(n, 0), 6 ** n)
    return p.numerator + p.denominator


def check(n=6, run=4):
    from itertools import product
    good = sum(1 for s in product(range(6), repeat=n) if "5" * run in "".join(map(str, s)))
    p = Fraction(good, 6 ** n)
    return p.numerator + p.denominator
