"""ข้อ 9 — B = {0, 1/2, …, 5/6} and C = {1/2, …, 6/7}, sharing 1/2 to 5/6; the two differences are given the wrong way round.

``check`` works with number pairs in lowest terms."""
from fractions import Fraction as F
from math import gcd

PARAMS = {'ask': True}
ANSWER = '2'
VARIANTS = [{'ask': False}]


def solve(ask=True):
    B, C = {1 - F(1, y) for y in range(1, 7)}, {F(y, y + 1) for y in range(1, 7)}
    said = {F(k, k + 1) for k in range(1, 7)}
    true = (B | C == said, B & C == said - {F(6, 7)}, B - C == {F(6, 7)}, C - B == {F(0)})
    return ', '.join(str(i) for i, t in enumerate(true, 1) if t == ask)


def check(ask=True):
    def low(p, q):
        return p // gcd(p, q), q // gcd(p, q)
    B, C = [low(y - 1, y) for y in range(1, 7)], [low(y, y + 1) for y in range(1, 7)]
    said = [(k, k + 1) for k in range(1, 7)]
    true = (sorted({*B, *C}) == said, [x for x in B if x in C] == said[:5],
            [x for x in B if x not in C] == [(6, 7)], [x for x in C if x not in B] == [(0, 1)])
    return ', '.join(str(i) for i, t in enumerate(true, 1) if t == ask)
