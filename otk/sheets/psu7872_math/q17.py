"""ข้อ 17 — five years ago father, mother and the two children averaged 28 (112), so 132 now; the six now total 300, leaving 168 for
the grandparents: grandfather 85.

The answer is the grandfather's age. ``check`` tries every age."""

from fractions import Fraction

PARAMS = {'ago': 5, 'mean4': 28, 'mean6': 50, 'gap': 2}
ANSWER = 85
VARIANTS = [{'gap': 4}, {'mean6': 48}, {'mean4': 30}]


def solve(ago=5, mean4=28, mean6=50, gap=2):
    rest = 6 * mean6 - (4 * mean4 + 4 * ago)
    v = Fraction(rest + gap, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(ago=5, mean4=28, mean6=50, gap=2):
    four = 4 * mean4 + 4 * ago
    return next((g for g in range(0, 200) if four + g + (g - gap) == 6 * mean6), None)
