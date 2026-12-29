"""ข้อ 56 — 6.5 + 3 · ((13 + a)/2 − 3 − a)/6 = 7.

``check`` tries whole a and walks along the classes to the middle."""
from fractions import Fraction as F

PARAMS = {'med': F(7)}
ANSWER = 5
VARIANTS = [{'med': F(15, 2)}, {'med': F(29, 4)}]


def solve(med=F(7)):
    return 7 - 4 * (med - F(13, 2))


def check(med=F(7)):
    for a in range(60):
        need, at = F(13 + a, 2), F(1, 2)
        for f in (3, a, 6, 4):
            if need <= f:
                at += 3 * need / f
                break
            need, at = need - f, at + 3
        if at == med:
            return a
