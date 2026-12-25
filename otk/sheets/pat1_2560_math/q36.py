"""ข้อ 36 — f(60) = 63, and f(61) = f(f(57)) = f(60) = 63; the same step gives f(n) = 63 for every n > 60, so the value is 63.

f(n) = n + c for n ≤ N and f(f(n − c − 1)) above it. ``check`` follows the recursion."""
from functools import lru_cache

PARAMS = {'N': 60, 'c': 3, 'n': 60, 'times': 3}
ANSWER = 63
VARIANTS = [{'n': 40, 'times': 4}, {'N': 25, 'c': 5, 'n': 31}, {'N': 10, 'c': 2, 'n': 3, 'times': 6}]


def solve(N, c, n, times):
    for _ in range(times):
        n = min(n, N) + c
    return n


def check(N, c, n, times):
    @lru_cache(maxsize=None)
    def f(k):
        return f(f(k - c - 1)) if k > N else k + c
    for _ in range(times):
        n = f(n)
    return n
