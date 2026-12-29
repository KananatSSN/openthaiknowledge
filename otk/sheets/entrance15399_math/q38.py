"""ข้อ 38 — 2: 1 − 10/84 = 37/42. In 1 the eleven sums are not equally likely, and 3 is 1/2.

``check`` lists the outcomes."""
from fractions import Fraction as F
from itertools import combinations, permutations, product

PARAMS = {'red': 5}                             # red balls among the nine
ANSWER = '(2)'
VARIANTS = [{'red': 4}]


def solve(red=5):
    return '(2)' if 1 - F(red * (red - 1) * (red - 2), 504) == F(37, 42) else 'ไม่มี'


def check(red=5):
    s = [a + b for a, b in product(range(1, 7), repeat=2)]
    one = F(s.count(3), 36) == F(1, 11)
    d = [not all(b < red for b in c) for c in combinations(range(9), 3)]
    ends = [a < 5 for a, b in permutations(range(10), 2)]       # the first two in the row; 0 to 4 are boys
    t = (one, F(sum(d), len(d)) == F(37, 42), F(sum(ends), len(ends)) == F(1, 10))
    return ', '.join(f'({i})' for i, v in enumerate(t, 1) if v) or 'ไม่มี'
