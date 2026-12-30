"""ข้อ 66 — C(8, 2) · C(n, 2) = 420 gives n(n − 1) = 30, which is P(n, 2).

``check`` counts parallelograms for growing n; N is the number of parallelograms."""
from itertools import combinations

PARAMS = {'N': 420}
ANSWER = 30
VARIANTS = [{'N': 588}]


def solve(N=420):
    return N // 28 * 2


def check(N=420):
    for n in range(2, 30):
        count = sum(1 for _ in combinations(range(8), 2) for _ in combinations(range(n), 2))
        if count == N:
            return n * (n - 1)
    raise ValueError('no n')
