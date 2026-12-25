"""ข้อ 44 — f(2, 2) = 1, f(2, 3) = f(1, 2) + f(2, 2) + f(3, 2) = 2, f(3, 3) = 1, so f(2, 4) = 1 + 2 + 1 = 4.

``solve`` follows the recursion down; ``check`` fills the table a column at a time."""
from functools import lru_cache

PARAMS = {'n': 2, 'm': 4}
ANSWER = 4
VARIANTS = [{'m': 6}, {'n': 3, 'm': 7}, {'n': 5, 'm': 9}]


@lru_cache(maxsize=None)
def value(n, m):
    if n == 1:
        return 1
    if n > m:
        return 0
    return value(n - 1, m - 1) + value(n, m - 1) + value(n + 1, m - 1)


def solve(n, m):
    return value(n, m)


def check(n, m):
    column = [0, 1] + [0] * (m + 3)                      # f(·, 1), index = first argument
    for _ in range(m - 1):
        column = [0, 1] + [sum(column[i - 1:i + 2]) for i in range(2, m + 3)] + [0, 0]
    return column[n]
