"""ข้อ 16 — 20 and 5.

``check`` tries both values; m and w are the differences."""
from fractions import Fraction

PARAMS = {'m': 20, 'w': 15}
ANSWER = 145
VARIANTS = [{'m': 20, 'w': 12}]


def solve(m=20, w=15):
    large, small = m, Fraction(w, 3)
    return 6 * large + 5 * small


def check(m=20, w=15):
    good = [4 * a + 2 * b + 2 * a + 3 * b for a in range(1, 99) for b in range(1, a) if 4 * a + 2 * b - 3 * a - 2 * b == m and 2 * a + 6 * b - 2 * a - 3 * b == w]
    return good[0] if len(good) == 1 else None

