"""ข้อ 14 — 1/2 · 2/3 · … · 199/200 = 1/200.

``check`` runs the program; a is the 1000."""
from fractions import Fraction

PARAMS = {'a': 1000}
ANSWER = 5
VARIANTS = [{'a': 1400}]


def solve(a=1000):
    return Fraction(a, 199 + 1)


def check(a=1000):
    v = Fraction(a)
    for k in range(2, 201):
        v -= v / k
    return v

