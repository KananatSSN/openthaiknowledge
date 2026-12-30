"""ข้อ 19 — D = A + (3/5)(4, −3) = (2/5, −4/5), so a + b = −2/5.

``check`` finds the point of the line nearest to C by ternary search; cy is the second coordinate of C."""
from fractions import Fraction

PARAMS = {'cy': 4}
ANSWER = -2 / 5
VARIANTS = [{'cy': 9}]
TOL = 1e-6


def solve(cy=4):
    t = Fraction(6 * 4 - 3 * (cy - 1), 25)
    return float(-1 + t * (4 - 3))


def check(cy=4):
    lo, hi = -50.0, 50.0

    def far(t):
        return (-2 + 4 * t - 4) ** 2 + (1 - 3 * t - cy) ** 2
    for _ in range(200):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if far(a) < far(b) else (a, hi)
    return -1 + lo
