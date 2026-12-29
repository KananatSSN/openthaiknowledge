"""ข้อ 36 — AP = (u + v)/2 and AQ = 2u/5, so PQ = −u/10 − v/2.

``check`` uses coordinates in two parallelograms."""
from fractions import Fraction as F

PARAMS = {'q': 2, 'r': 3}                       # AQ : QB
ANSWER = '4'
VARIANTS = [{'q': 2, 'r': 1}]
_O = ((F(1, 6), F(-1, 2)), (F(7, 6), F(1, 2)), (F(-1, 10), F(-1, 10)), (F(-1, 10), F(-1, 2)))


def solve(q=2, r=3):
    w = (F(q, q + r) - F(1, 2), F(-1, 2))
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == w)


def check(q=2, r=3):
    ok = {'1', '2', '3', '4'}
    for B, D in (((6, 0), (2, 5)), ((5, 1), (-1, 4))):       # A is the origin
        C = (B[0] + D[0], B[1] + D[1])
        P = (F(C[0], 2), F(C[1], 2))
        Q = (F(B[0] * q, q + r), F(B[1] * q, q + r))
        for i, (a, b) in enumerate(_O, 1):
            if any(a * s + b * t != y - x for s, t, x, y in zip(B, D, P, Q)):
                ok.discard(str(i))
    return ', '.join(sorted(ok))
