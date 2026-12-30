"""ข้อ 3 — πd²/8 = 13π/8 gives d² = 13 = 2² + 3², so the triangle has 3 m² and the gravel costs 180.

``check`` tries x; k is the 13."""
PARAMS = {'k': 13}
ANSWER = 180
VARIANTS = [{'k': 25}]


def solve(k=13):
    # x(x + 1) = (d² − 1)/2
    return (k - 1) / 4 * 60


def check(k=13):
    x = next(v for v in range(1, 100) if v * v + (v + 1) ** 2 == k)
    return x * (x + 1) / 2 * 60

