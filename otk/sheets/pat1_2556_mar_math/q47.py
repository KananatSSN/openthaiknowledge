"""ข้อ 47 — x is predicted from y: Σxy − n·x̄·ȳ = 428 − 324 = 104 and Σy² − n·ȳ² = 268 − 216 = 52, slope 2. x = 9 + 2(7.5 − 6) = 12.

``sums`` are Σxy and Σy² with n = 6, x̄ = 9, ȳ = 6; ``y`` is the 7.5. Σx² = 694 is not needed. ``check`` solves the normal
equations."""
from fractions import Fraction

PARAMS = {'sums': (428, 268), 'y': Fraction(15, 2)}
ANSWER = 12
VARIANTS = [{'y': 4}, {'sums': (376, 268)}, {'sums': (350, 242), 'y': 8}]


def solve(sums, y):
    slope = Fraction(sums[0] - 6 * 9 * 6, sums[1] - 6 * 36)
    return 9 + slope * (y - 6)


def check(sums, y):
    # Σx = na + cΣy, Σxy = aΣy + cΣy²
    n, sx, sy = 6, 54, 36
    det = Fraction(n * sums[1] - sy * sy)
    a = (sx * sums[1] - sy * sums[0]) / det
    c = (n * sums[0] - sx * sy) / det
    return a + c * y
