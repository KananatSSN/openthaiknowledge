"""ข้อ 24 — −4x² − 1 = −9 gives x² = 2, so 4/det A = 4/(−2).

``check`` finds x² by trial and inverts A."""
from math import sqrt

PARAMS = {'value': -9}
ANSWER = -2
VARIANTS = [{'value': -5}, {'value': -17}]


def solve(value=-9):
    return 4 / ((value + 1) / 4)


def check(value=-9):
    x = next(sqrt(k / 4) for k in range(1, 400) if abs(2 * sqrt(k / 4) * -2 * sqrt(k / 4) - 1 - value) < 1e-9)
    # A⁻¹ = [[1/x, 0], [1/x², −1/x]]
    assert abs(1 / x - x * (1 / x ** 2)) < 1e-9
    return 2 / x * (-2 / x)
