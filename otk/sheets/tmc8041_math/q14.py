"""ข้อ 14 — p ∗ x is true only when both are false: p false and q ∗ r false, which leaves 3 of the 4 cases of q, r.

``check`` runs through the table; twice = True takes p ∗ (q ∗ q) instead."""
from itertools import product

PARAMS = {'twice': False}
ANSWER = 3
VARIANTS = [{'twice': True}]


def solve(twice=False):
    # q ∗ q is ~q, so p ∗ (q ∗ q) is true for p false and q true: 2 of the 8 rows
    return 2 if twice else 3


def check(twice=False):
    table = {(True, True): False, (True, False): False, (False, True): False, (False, False): True}
    return sum(table[p, table[q, q if twice else r]] for p, q, r in product((True, False), repeat=3))
