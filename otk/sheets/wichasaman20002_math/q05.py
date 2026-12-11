"""ข้อ 5 — no x-intercept means m² − 64 < 0: m = −7, …, 7, fifteen integers.

The answer is how many integers m give x² + mx + c no real root. ``check`` tests each m by scanning the
quadratic's minimum."""

import math

PARAMS = {'c': 16}
ANSWER = 15
VARIANTS = [{'c': 15}, {'c': 1}, {'c': 50}]


def solve(c=16):
    r = math.isqrt(4 * c)
    if r * r == 4 * c:
        r -= 1                                        # m² < 4c strictly
    return 2 * r + 1


def check(c=16):
    return sum(1 for m in range(-200, 201) if (-m / 2) ** 2 + m * (-m / 2) + c > 0)
