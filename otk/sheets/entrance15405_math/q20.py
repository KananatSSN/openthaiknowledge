"""ข้อ 20 — The range is {−2, 0}, so P(A) = {∅, {−2}, {0}, {−2, 0}}, which is not listed: 1 has {−2, 0} twice and no {0}.

``check`` compares sets, writing the options out."""
from itertools import combinations

PARAMS = {'r': ((1, -2), (0, 0))}
ANSWER = '5'
VARIANTS = [{'r': ((1, -2), (3, -2))}]


def solve(r=((1, -2), (0, 0))):
    return '5' if len({y for x, y in r}) == 2 else 'ไม่มี'


def check(r=((1, -2), (0, 0))):
    def f(*v):
        return frozenset(v)
    e = f()
    R = sorted({y for x, y in r})
    P = {f(*c) for k in range(len(R) + 1) for c in combinations(R, k)}
    opts = ({e, f(-2), f(-2, 0), f(0, -2)}, {e, f(1), f(1, 0), f(0, 1)}, {f(-2), f(e), f(-2, 0), e}, {e, f(1, -2), f(0, 0), f((1, -2), (0, 0))})
    hit = [str(i) for i, o in enumerate(opts, 1) if o == P]
    return ', '.join(hit) or ('5' if len(P) == 4 else 'ไม่มี')
