"""ข้อ 30 — M1, M3, X1, X2, B1 and B2 use 1,150 MB.

``check`` builds the set from two apps of three kinds; p lists kind and memory."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'p': [('t', 200), ('t', 300), ('t', 200), ('g', 350), ('g', 150), ('m', 300), ('m', 100), ('b', 90), ('b', 260)]}
ANSWER = 115
VARIANTS = [{'p': [('t', 200), ('t', 300), ('t', 200), ('g', 350), ('g', 150), ('m', 330), ('m', 100), ('b', 90), ('b', 260)]}]


def solve(p=[('t', 200), ('t', 300), ('t', 200), ('g', 350), ('g', 150), ('m', 300), ('m', 100), ('b', 90), ('b', 260)]):
    good = {sum(p[i][1] for i in s) for s in combinations(range(9), 6)
            if 0 in s and 8 in s and sum(p[i][0] == 't' for i in s) < 3 and len({p[i][0] for i in s}) < 4 and sum(p[i][1] for i in s) <= 1200}
    assert len(good) == 1
    return Fraction(good.pop(), 10)


def check(p=[('t', 200), ('t', 300), ('t', 200), ('g', 350), ('g', 150), ('m', 300), ('m', 100), ('b', 90), ('b', 260)]):
    # at most two messages and three kinds: two apps of each of three kinds
    memory = lambda k: [m for kind, m in p if kind == k]
    totals = [memory('t')[0] + t + sum(memory('b')) + sum(memory(k)) for t in memory('t')[1:] for k in 'gm']
    return next(t for t in totals if t <= 1200) / 10
