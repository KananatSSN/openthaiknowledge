"""ข้อ 76 — M(a, c) = c, m(c, d) = c, m(d, b) = b, M(c, b) = c: the value is c.

``check`` evaluates for many ordered quadruples; t is the letter written in the two places of c."""
from itertools import combinations

PARAMS = {'t': 'c'}
ANSWER = 'c'
VARIANTS = [{'t': 'a'}]


def solve(t='c'):
    # m(M(a, t), d) = t and M(t, m(d, b)) = M(t, b)
    return max(t, 'b')


def check(t='c'):
    M, m = max, min
    names = set()
    for row in combinations(range(-4, 5), 4):
        a, b, c, d = row
        v = {'a': a, 'b': b, 'c': c, 'd': d}[t]
        names.add('abcd'[row.index(M(m(M(a, v), d), M(v, m(d, b))))])
    assert len(names) == 1
    return names.pop()
