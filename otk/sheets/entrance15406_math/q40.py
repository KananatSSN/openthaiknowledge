"""ข้อ 40 — A · M = 4I, so A⁻¹ = M/4.

``check`` finds A and multiplies it by the options."""
from fractions import Fraction as F

PARAMS = {'k': 4}                               # AM = kI
ANSWER = '2'
VARIANTS = [{'k': 2}]
_O = (((1, 2), (3, 4)), ((1, 4), (9, 16)), ((3, 4), (6, 8)), ((2, 8), (18, 32)))
_M = ((4, 16), (36, 64))


def solve(k=4):
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if all(k * o[r][c] == _M[r][c] for r in (0, 1) for c in (0, 1))) or '5'


def check(k=4):
    (a, b), (c, d) = _M
    n = a * d - b * c
    A = ((F(k * d, n), F(-k * b, n)), (F(-k * c, n), F(k * a, n)))
    ok = []
    for i, o in enumerate(_O, 1):
        if [[sum(A[r][j] * o[j][s] for j in (0, 1)) for s in (0, 1)] for r in (0, 1)] == [[1, 0], [0, 1]]:
            ok.append(str(i))
    return ', '.join(ok) or '5'
