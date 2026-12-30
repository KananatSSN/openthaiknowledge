"""ข้อ 27 — a_n = 50 for 2500 ≤ n ≤ 2563, so the difference is 50j with j = 2563 − k; the first square is 100 for j = 2: k = 2561.

``check`` goes down from the top; N is 2563."""
from math import isqrt

PARAMS = {'N': 2563}
ANSWER = 2561
VARIANTS = [{'N': 2200}]


def solve(N=2563):
    r = isqrt(N)
    j = next(j for j in range(1, 10 ** 4) if isqrt(r * j) ** 2 == r * j)
    assert N - j >= r * r - 1
    return N - j


def check(N=2563):
    sums = [0]
    for n in range(1, N + 1):
        sums.append(sums[-1] + int(n ** 0.5))
    squares = {s * s for s in range(1, 1000)}
    return max(k for k in range(1, N) if sums[N] - sums[k] in squares)
