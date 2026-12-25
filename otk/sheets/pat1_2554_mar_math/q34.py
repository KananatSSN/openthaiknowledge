"""ข้อ 34 — (a − 7)(a + 4) + 30 = 0 gives a = 1 or 2, and a > √3 leaves 2. L is y = x + 1, and x² − kx + k = 0 has one root for k = 4.

The 2 of 2k is ``m``. ``check`` tries a and k."""
from fractions import Fraction

PARAMS = {'m': 2}
ANSWER = 4
VARIANTS = [{'m': 3}, {'m': 5}, {'m': 4}]


def solve(m):
    # x² − kx + (m − 1)k = 0
    return 4 * (m - 1)


def check(m):
    a = next(Fraction(n, 4) for n in range(7, 80) if (Fraction(n, 4) - 7) * (Fraction(n, 4) + 4) + (3 - 8) * (3 - 9) == 0)
    slope = Fraction(8 - 3) / (7 - a)
    c = 3 - slope * a
    return next(k for k in range(1, 500) if (k * slope) ** 2 - 4 * (m * k - k * c) == 0)
