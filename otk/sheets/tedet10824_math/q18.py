"""ข้อ 18 — Between n² and (n + 1)² lie 2n numbers.

``check`` counts them; n is the 100."""
from math import sqrt

PARAMS = {'n': 100}
ANSWER = 200
VARIANTS = [{'n': 60}]


def solve(n=100):
    return 2 * n


def check(n=100):
    return sum(n < sqrt(k) < n + 1 for k in range(n * n - 5, (n + 1) ** 2 + 5))

