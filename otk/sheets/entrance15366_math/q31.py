"""ข้อ 31 — 2(n!)² rows to (n − 1)! n! circles is 2n = 10, so 5 of each; C(10, 2) − C(5, 2).

``check`` counts rows and circles place by place."""
from itertools import combinations
from math import comb

PARAMS = {'ratio': 10}
ANSWER = 35
VARIANTS = [{'ratio': 8}, {'ratio': 12}]


def solve(ratio=10):
    n = ratio // 2
    return comb(2 * n, 2) - comb(n, 2)


def check(ratio=10):
    def fill(turn, left):
        if sum(left) == 0:
            return 1
        rest = [left[0] - (turn == 0), left[1] - (turn == 1)]
        return left[turn] * fill(1 - turn, rest) if left[turn] else 0
    # a circle: one man sits still, a woman comes next
    n = next(n for n in range(1, 20) if fill(0, [n, n]) + fill(1, [n, n]) == ratio * fill(1, [n - 1, n]))
    return sum('M' in pair for pair in combinations('M' * n + 'W' * n, 2))
