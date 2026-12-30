"""ข้อ 22 — 2⁵ = 32 sets contain t, m, c, and two of these also contain 2, 5, 6, 3: 30.

``check`` lists the subsets; more is the number of further elements of X."""
from itertools import combinations

PARAMS = {'more': 0}
ANSWER = 30
VARIANTS = [{'more': 1}]


def solve(more=0):
    return 2 ** (5 + more) - 2 ** (1 + more)


def check(more=0):
    X = ['i', 't', 'm', 'c', 2, 5, 6, 3] + [f'z{k}' for k in range(more)]
    count = 0
    for n in range(len(X) + 1):
        for Y in combinations(X, n):
            count += {'t', 'm', 'c'} <= set(Y) and not {2, 5, 6, 3} <= set(Y)
    return count
