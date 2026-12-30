"""ข้อ 11 — 4 + 4 + 4 + 3 refutes statement 1 and 9 + 2 + 2 + 2 refutes 2 and 3: none must be true.

The answer is the option letter; ``check`` lists all results; s is the number of goals."""
from itertools import product

PARAMS = {'s': 15}
ANSWER = 'E'
VARIANTS = [{'s': 17}]


def solve(s=15):
    # 1 fails when all can have at most 4; k or more teams above the limit fail when k − 1 teams take the rest
    good = [s > 16, s > 100, s > 100]
    return 'D' if sum(good) > 1 else 'ABC'[good.index(True)] if any(good) else 'E'


def check(s=15):
    results = [v for v in product(range(2, s), repeat=4) if sum(v) == s]
    good = [all(sum(g > lim for g in v) >= k for v in results) for k, lim in ((1, 4), (2, 3), (3, 2))]
    return 'D' if sum(good) > 1 else 'ABC'[good.index(True)] if any(good) else 'E'

