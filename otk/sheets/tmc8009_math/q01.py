"""ข้อ 1 — In units of √3 the sums are 1 + 6, 2 + 5, 3 + 4 and 1 + 2 + 4, all 7, and √147 = 7√3: four values.

``check`` compares floating numbers; n is the 147."""
from math import isqrt, sqrt

PARAMS = {'n': 147}
ANSWER = 4
VARIANTS = [{'n': 108}]
SUMS = ((3, 108), (12, 75), (27, 48), (3, 12, 48))


def solve(n=147):
    return sum(sum(isqrt(v // 3) for v in s) == isqrt(n // 3) for s in SUMS)


def check(n=147):
    return sum(abs(sum(sqrt(v) for v in s) - sqrt(n)) < 1e-9 for s in SUMS)

