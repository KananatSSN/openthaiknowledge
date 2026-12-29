"""ข้อ 32 — Two of the four children are fixed, the other two are free: 2² = 4.

``check`` lists the families."""
from itertools import product

PARAMS = {'n': 4}
ANSWER = 4
VARIANTS = [{'n': 5}]


def solve(n=4):
    return 2 ** (n - 2)


def check(n=4):
    return sum(f[1] == 'G' and f[3] == 'B' for f in product('BG', repeat=n))
