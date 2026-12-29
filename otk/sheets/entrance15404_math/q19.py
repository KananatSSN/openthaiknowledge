"""ข้อ 19 — The coefficients of variation are 2.42, 2.35, 2.32, 2.27 and 2.29 per cent: D is the least.

``check`` compares fractions."""
from fractions import Fraction as F

PARAMS = {'s': (29, 27, 26, 25, 24)}            # in tenths
ANSWER = '4'
VARIANTS = [{'s': (29, 27, 26, 25, 22)}]
_M = (120, 115, 112, 110, 105)


def solve(s=(29, 27, 26, 25, 24)):
    v = [a / b for a, b in zip(s, _M)]
    return str(v.index(min(v)) + 1)


def check(s=(29, 27, 26, 25, 24)):
    best = [i for i in range(5) if all(F(_M[i], s[i]) >= F(_M[j], s[j]) for j in range(5))]
    return ', '.join(str(i + 1) for i in best)
