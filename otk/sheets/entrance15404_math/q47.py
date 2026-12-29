"""ข้อ 47 — One head in three throws: 3/8. A pair has 6/36, less than 30/36; 5 is the rule for a union.

``check`` lists the outcomes."""
from fractions import Fraction as F
from itertools import combinations, product

PARAMS = {'p': F(1, 3)}                         # the value in statement 4
ANSWER = '4'
VARIANTS = [{'p': F(3, 8)}]


def solve(p=F(1, 3)):
    return '4' if p != F(3, 8) else 'ไม่มี'


def check(p=F(1, 3)):
    D = list(product(range(1, 7), repeat=2))
    same = sum(a == b for a, b in D)
    S = range(4)
    E = [set(c) for k in range(5) for c in combinations(S, k)]
    sure = [e for e in E if F(len(e), 4) == 1]
    never = [e for e in E if len(e) == 0]
    T = [t.count('H') == 1 for t in product('HT', repeat=3)]
    t = (same < len(D) - same, sure == [set(S)], never == [set()], F(sum(T), len(T)) == p,
         all(len(a & b) + len(a | b) == len(a) + len(b) for a in E for b in E))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v) or 'ไม่มี'
