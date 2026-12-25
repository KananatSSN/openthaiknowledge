"""ข้อ 38 — for x < 4 the fraction is (2x − 8)(2x + √…)/(3x − 12) → (2/3)·16 = 32/3. So 4k/3 = 32/3, k = 8, and f(9) = 24.

The root is √(4x² − mx + 4m), m = 3 as printed. ``check`` evaluates the fraction just below 4."""
from fractions import Fraction

PARAMS = {'m': 3}
ANSWER = 24
TOL = 1e-3
VARIANTS = [{'m': 6}, {'m': 2}, {'m': 12}]


def solve(m):
    k = Fraction(2 * 16, m) * Fraction(3, 4)
    return k * (k + 1) / 3 if k + 1 >= 4 else None


def check(m):
    x = 4 - 1e-6
    left = (2 * x - 8) / (2 * x - (4 * x * x - m * x + 4 * m) ** 0.5)
    k = left * 3 / 4
    return k * (k + 1) / 3 if k + 1 >= 4 else None
