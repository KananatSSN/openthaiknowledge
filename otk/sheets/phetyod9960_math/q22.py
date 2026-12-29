"""ข้อ 22 — (x − 2004)(y − 2547) = 2004 · 2547 = 2²·3³·167·283, with both factors positive: 3·4·2·2 = 48.

``check`` counts divisor pairs directly."""
from math import isqrt

PARAMS = {'b': 2004}
ANSWER = 48
VARIANTS = [{'b': 2003}]


def solve(b=2004):
    n, total, p = b * 2547, 1, 2
    while n > 1:
        k = 0
        while n % p == 0:
            n, k = n // p, k + 1
        total *= k + 1
        p += 1
    return total


def check(b=2004):
    N = b * 2547
    # y − 2547 = t > 0 is needed for x > 0
    pairs = [t for t in range(1, isqrt(N) + 1) if N % t == 0]
    return 2 * len(pairs) - (isqrt(N) ** 2 == N)
