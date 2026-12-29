"""ข้อ 6 — physics and biology make one block: 5!/(2! 2!) · 2.

``check`` lists the different rows."""
from itertools import permutations
from math import factorial

PARAMS = {'m': 2, 'c': 2}
ANSWER = 60
VARIANTS = [{'m': 3}, {'c': 1}]


def solve(m=2, c=2):
    return 2 * factorial(m + c + 1) // (factorial(m) * factorial(c))


def check(m=2, c=2):
    rows = set(permutations('M' * m + 'C' * c + 'PB'))
    return sum(abs(r.index('P') - r.index('B')) == 1 for r in rows)
