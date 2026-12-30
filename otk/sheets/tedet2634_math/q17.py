"""ข้อ 17 — 926 and 962.

``check`` tries all three-digit numbers; m is the 854."""
from itertools import permutations

PARAMS = {'m': 854}
ANSWER = 2
VARIANTS = [{'m': 654}]


def solve(m=854):
    return sum(100 * a + 10 * b + c > m for a, b, c in permutations((2, 6, 9)))


def check(m=854):
    return sum(sorted(str(v)) == ['2', '6', '9'] for v in range(m + 1, 1000))

