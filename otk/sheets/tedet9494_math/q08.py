"""ข้อ 8 — 3 · 72 − 2 · 18.

``check`` cuts the shape into quarters of squares; d is the diagonal."""
from fractions import Fraction

PARAMS = {'d': 12}
ANSWER = 180
VARIANTS = [{'d': 8}]


def solve(d=12):
    return 3 * Fraction(d * d, 2) - 2 * Fraction(d * d, 8)


def check(d=12):
    # cells of one unit in the turned grid: a square is n by n, its area d² / 2
    n = 4
    cells = {(x + k * n // 2, y + k * n // 2) for k in range(3) for x in range(n) for y in range(n)}
    return len(cells) * d * d / 2 / n ** 2

