"""ข้อ 8 — x = y + 3 and 2x + y = 6 give x = 3, y = 0, so the value is 54 + 4 = 58.

2ˣ = 2ᵐ·2ʸ with m = 3 in the paper. ``check`` runs through y in thirds."""
import math
from fractions import Fraction

PARAMS = {'m': 3, 'total': 6}
ANSWER = 58
VARIANTS = [{'total': 9}, {'m': 6}, {'m': 1, 'total': 8}]


def solve(m=3, total=6):
    y = (total - 2 * m) / 3
    return 2 * 3 ** (y + m) + 4 * 3 ** -y


def check(m=3, total=6):
    for k in range(-90, 91):
        y = Fraction(k, 3)
        x = (total - y) / 2
        if math.isclose(2 ** float(x), 2 ** m * 2 ** float(y)):
            return 2 * 3 ** float(x) + 4 / 3 ** float(y)
