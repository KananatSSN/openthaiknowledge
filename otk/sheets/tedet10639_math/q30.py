"""ข้อ 30 — The tens and the units are 9 and the hundreds 1.

``check`` divides every number; h is the smallest hundreds digit 1."""
from fractions import Fraction

PARAMS = {'h': 1}
ANSWER = 199
VARIANTS = [{'h': 3}]


def solve(h=1):
    return 100 * h + 99


def check(h=1):
    return min(range(100 * h, 1000), key=lambda n: Fraction(n, sum(map(int, str(n)))))
