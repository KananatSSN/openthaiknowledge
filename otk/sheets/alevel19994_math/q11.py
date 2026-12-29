"""ข้อ 11 — 543 steps take the term from 2568 down to 2025, so d = −543/543 = −1.

``check`` tries differences in tenths."""
from fractions import Fraction

PARAMS = {'i': 2025, 'ai': 2568, 'j': 2568, 'aj': 2025}
ANSWER = -1
VARIANTS = [{'aj': 3111}, {'i': 10, 'ai': 7, 'j': 30, 'aj': 57}, {'i': 4, 'ai': 20, 'j': 14, 'aj': 5}]


def solve(i=2025, ai=2568, j=2568, aj=2025):
    return Fraction(aj - ai, j - i)


def check(i=2025, ai=2568, j=2568, aj=2025):
    d, = [Fraction(k, 10) for k in range(-100, 101) if ai + (j - i) * Fraction(k, 10) == aj]
    return d
