"""ข้อ 31 — C is the middle of AB: PC = ½(PA + PB).

``check`` tests triangles."""
from fractions import Fraction as F

PARAMS = {'share': F(1, 2)}                     # AC/AB
ANSWER = '3'
VARIANTS = [{'share': F(1, 3)}]


def solve(share=F(1, 2)):
    return '3' if share == F(1, 2) else '5'


def check(share=F(1, 2)):
    good = [True] * 4
    for a, b in (((3, 2), (4, 0)), ((-1, 5), (2, 1)), ((0, 3), (6, -2))):       # from P
        c = tuple(p + share * (q - p) for p, q in zip(a, b))
        s, d = tuple(p + q for p, q in zip(a, b)), tuple(p - q for p, q in zip(a, b))
        t = (all(z == 4 * w for z, w in zip(c, d)), all(z == 2 * w for z, w in zip(c, s)), all(2 * z == w for z, w in zip(c, s)), all(4 * z == w for z, w in zip(c, s)))
        good = [g and v for g, v in zip(good, t)]
    return ', '.join(str(i) for i, g in enumerate(good, 1) if g) or '5'
