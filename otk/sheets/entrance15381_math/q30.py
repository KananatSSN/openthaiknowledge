"""ข้อ 30 — the two foreign tapes make one block: 6!/(3! 2!) orders, times 2.

``check`` lists the different rows."""
from itertools import permutations
from math import factorial

PARAMS = {'pop': 3, 'folk': 2}
ANSWER = 120
VARIANTS = [{'pop': 2}, {'folk': 1}]


def solve(pop=3, folk=2):
    return 2 * factorial(pop + folk + 1) // (factorial(pop) * factorial(folk))


def check(pop=3, folk=2):
    rows = set(permutations('P' * pop + 'F' * folk + 'EJ'))
    return sum(abs(r.index('E') - r.index('J')) == 1 for r in rows)
