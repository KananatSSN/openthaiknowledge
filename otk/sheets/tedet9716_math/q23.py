"""ข้อ 23 — (m² + 6m + 4)² = m(m + 2)(m + 4)(m + 6) + 16.

``check`` tries the numbers; d is the step 2."""
from math import isqrt

PARAMS = {'d': 2}
ANSWER = 16
VARIANTS = [{'d': 1}]


def solve(d=2):
    return d ** 4


def check(d=2):
    return next(k for k in range(1, 1000) if all(isqrt(m * (m + d) * (m + 2 * d) * (m + 3 * d) + k) ** 2 == m * (m + d) * (m + 2 * d) * (m + 3 * d) + k for m in range(1, 60)))

