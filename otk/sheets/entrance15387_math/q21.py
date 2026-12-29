"""ข้อ 21 — the sum of cubes is n²(n + 1)²/4, so the limit is 4.

``check`` adds cubes up to a large n."""
PARAMS = {'k': 1}                               # (kn⁴ + 1)/…
ANSWER = 4
TOL = 1e-3
VARIANTS = [{'k': 2}, {'k': 3}]


def solve(k=1):
    return 4 * k


def check(k=1):
    n = 10000
    return (k * n ** 4 + 1) / sum(i ** 3 for i in range(1, n + 1))
