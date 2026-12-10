"""ข้อ 20 — 1 to k have variance (k² − 1)/12 = 200, so k = 49.

The answer is k. ``check`` tries odd k."""

PARAMS = {'var': 200}
ANSWER = 49
VARIANTS = [{'var': 2}, {'var': 10}, {'var': 52}]


def solve(var=200):
    import math
    k = math.isqrt(12 * var + 1)
    assert k * k == 12 * var + 1
    return k


def check(var=200):
    for k in range(1, 1000, 2):
        m = (k + 1) / 2
        if abs(sum((x - m) ** 2 for x in range(1, k + 1)) / k - var) < 1e-9:
            return k
    return None
