"""ข้อ 23 — (m, n) = (39, 38) and (9, 2): 37 + 5.

``check`` searches n; c is the 77."""
from math import isqrt

PARAMS = {'c': 77}
ANSWER = 42
VARIANTS = [{'c': 33}]


def solve(c=77):
    return sum(abs((c // d + d) // 2 - (c // d - d)) for d in range(1, c) if c % d == 0 and d * d < c)


def check(c=77):
    return sum({abs(isqrt(n * n + c) - 2 * n) for n in range(1, c) if isqrt(n * n + c) ** 2 == n * n + c})

