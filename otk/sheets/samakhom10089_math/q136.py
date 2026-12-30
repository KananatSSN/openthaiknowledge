"""ข้อ 136 — x + y = xy gives (x − 1)(y − 1) = 1, so only (2, 2).

``check`` searches the pairs; k changes the equation to log(x + y) + log k = log x + log y."""
from math import isclose, log

PARAMS = {'k': 1}
ANSWER = 1
VARIANTS = [{'k': 4}]


def solve(k=1):
    # (x − k)(y − k) = k²
    return sum(k * k % d == 0 for d in range(1, k * k + 1))


def check(k=1):
    top = k * k + k
    return sum(isclose(log(x + y) + log(k), log(x) + log(y), rel_tol=1e-12) for x in range(1, top + 1) for y in range(1, top + 1))
