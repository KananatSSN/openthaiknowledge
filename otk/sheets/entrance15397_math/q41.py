"""ข้อ 41 — 1 splits A by B. In 2, B may be smaller than A′. 3 is 1/12. 4: 1 − 56/120 = 8/15.

``check`` lists events and outcomes."""
from fractions import Fraction as F
from itertools import combinations, product

PARAMS = {'left': 2}
ANSWER = '(1), (4)'
VARIANTS = [{'left': 3}]


def solve(left=2):
    r = 10 - left
    return '(1), (4)' if F(r * (r - 1) * (r - 2), 720) == F(7, 15) else '(1)'


def check(left=2):
    S = range(5)                                # five equal chances
    E = [set(c) for k in range(6) for c in combinations(S, k)]
    one = all(F(len(a), 5) == F(len(a & b), 5) + F(len(a - b), 5) for a in E for b in E)
    two = all(len(b) == 2 for a in E for b in E if len(a) == 3 and b and not a & b)
    three = F(sum(c == 'H' and d == 6 for c, d in product('HT', range(1, 7))), 12) == F(1, 4)
    v = [any(x < left for x in c) for c in combinations(range(10), 3)]
    return ', '.join(f'({i})' for i, t in enumerate((one, two, three, F(sum(v), len(v)) == F(8, 15)), 1) if t)
