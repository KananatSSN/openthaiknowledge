"""ข้อ 7 — (x² + 5x + 5)².

``check`` takes the square roots of three values; d is the step between the factors."""
from math import isqrt

PARAMS = {'d': 1}
ANSWER = 10
VARIANTS = [{'d': 2}]


def solve(d=1):
    # (x + a)(x + a + d)(x + a + 2d)(x + a + 3d) + d^4 with a = 1
    return 2 + 3 * d + 1 + 3 * d + d * d


def check(d=1):
    def g(x):
        v = (x + 1) * (x + 1 + d) * (x + 1 + 2 * d) * (x + 1 + 3 * d) + d ** 4
        return isqrt(v) if isqrt(v) ** 2 == v else None
    n = g(0)
    m = g(1) - 1 - n
    return m + n if all(g(x) == x * x + m * x + n for x in range(9)) else None

