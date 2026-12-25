"""ข้อ 36 — as printed, a − b > 1 is asked of all a and b in A, which already fails for a = b: no subset qualifies, 0.

The intended condition is probably |a − b| > 1 for different a and b, which gives 26 (``apart`` = True). ``check`` tests
every subset."""
from itertools import combinations

PARAMS = {'n': 7, 'apart': False}
ANSWER = 0
VARIANTS = [{'apart': True}, {'n': 5, 'apart': True}, {'n': 9}]


def solve(n, apart):
    if not apart:
        return 0
    a, b = 1, 1                                          # subsets of {1, …, n} with no two neighbours: Fibonacci
    for _ in range(n):
        a, b = b, a + b
    return b - n - 1


def check(n, apart):
    count = 0
    for size in range(2, n + 1):
        for A in combinations(range(1, n + 1), size):
            if apart:
                count += all(abs(a - b) > 1 for a in A for b in A if a != b)
            else:
                count += all(a - b > 1 for a in A for b in A)
    return count
