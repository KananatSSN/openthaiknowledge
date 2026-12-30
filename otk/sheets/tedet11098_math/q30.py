"""ข้อ 30 — The solutions are (1,1,1,2,5), (1,1,1,3,3) and (1,1,2,2,2).

``check`` searches all numbers; n is the number of letters 5."""
from itertools import combinations_with_replacement
from math import prod

PARAMS = {'n': 5}
ANSWER = 7
VARIANTS = [{'n': 4}]


def solve(n=5):
    # with only d and e above 1: (d − 1)(e − 1) = n − 1, and d + e is largest for d = 2;
    # three numbers above 1 leave a smaller value
    best = 0
    for d in range(2, n + 1):
        if (n - 1) % (d - 1) == 0:
            best = max(best, d + (n - 1) // (d - 1) + 1)
    return best


def check(n=5):
    out = [prod(t[:-1]) + t[-1] for t in combinations_with_replacement(range(1, 2 * n + 1), n) if prod(t) == sum(t)]
    return max(out)
