"""ข้อ 26 — with x in both, A has 5x and B has 4x, so 4x + 3x = 112, x = 16 and the union has 8x = 128.

``pa`` and ``pb`` are the percentages 20 and 25. ``check`` tries sizes of A and B."""
from fractions import Fraction

PARAMS = {'pa': 20, 'pb': 25, 'diff': 112}
ANSWER = 128
VARIANTS = [{'diff': 56}, {'pa': 50, 'diff': 40}, {'pa': 10, 'pb': 40, 'diff': 105}]


def solve(pa, pb, diff):
    a, b = Fraction(100, pa), Fraction(100, pb)
    x = diff / (a + b - 2)
    return diff + x


def check(pa, pb, diff):
    for x in range(1, diff + 1):
        a, b = Fraction(100 * x, pa), Fraction(100 * x, pb)
        if a - x + b - x == diff:
            return a + b - x
    return None
