"""ข้อ 33 — (3(w + 5) + 2w)/5 = 43 gives w = 40, so the ratio is 45 : 40 = 9 : 8.

``check`` tries every average of the girls in tenths."""
from fractions import Fraction

PARAMS = {'m': 3, 'w': 2, 'mean': 43, 'gap': 5}
ANSWER = '9:8'
VARIANTS = [{'gap': 10, 'mean': 46}, {'m': 1, 'w': 1, 'mean': 50, 'gap': 20}]


def solve(m=3, w=2, mean=43, gap=5):
    girls = mean - Fraction(m * gap, m + w)
    r = (girls + gap) / girls
    return f'{r.numerator}:{r.denominator}'


def check(m=3, w=2, mean=43, gap=5):
    (g,) = [Fraction(i, 10) for i in range(1, 1001) if m * (Fraction(i, 10) + gap) + w * Fraction(i, 10) == mean * (m + w)]
    r = (g + gap) / g
    return f'{r.numerator}:{r.denominator}'
