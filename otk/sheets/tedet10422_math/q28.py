"""ข้อ 28 — The middle one holds 3 small ones and the large one 6.

``check`` tries the sizes; w is the water in ml."""
from fractions import Fraction

PARAMS = {'w': 2000}
ANSWER = 100
VARIANTS = [{'w': 2400}]


def solve(w=2000):
    # pictures 1 and 3: one middle glass for 3 small ones; pictures 1 and 2: a large one for a middle one and 3 small ones
    middle = 8 - 5
    large = middle + 5 - 2
    return Fraction(w, large + 3 * middle + 5)


def check(w=2000):
    return next(s for s in range(10, 999, 10) for m in range(s, 999, 10) if 2 * (w - 3 * m - 5 * s) + 2 * m + 2 * s == w and w - 3 * m - 5 * s + 2 * m + 8 * s == w)

