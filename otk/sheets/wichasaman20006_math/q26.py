"""ข้อ 26 — the median of an odd-length arithmetic sequence is its middle term, which is also its mean: 9·15 = 135.

``check`` builds arithmetic sequences with several common differences and adds them."""
from fractions import Fraction
from statistics import median

PARAMS = {'n': 9, 'med': 15}
ANSWER = 135
VARIANTS = [{'n': 7, 'med': 4}, {'n': 10, 'med': Fraction(5, 2)}, {'n': 5, 'med': -3}]


def solve(n=9, med=15):
    return n * med


def check(n=9, med=15):
    sums = set()
    for d in (Fraction(1), Fraction(-3), Fraction(7, 2)):
        a1 = med - d * Fraction(n - 1, 2)
        seq = [a1 + k * d for k in range(n)]
        assert median(seq) == med
        sums.add(sum(seq))
    return sums.pop() if len(sums) == 1 else None
