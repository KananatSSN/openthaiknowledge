"""ข้อ 41 — 7x⁶ · 1/(2x) = (7/2)x⁵. C(7, 4) = 35 with 7 odd, 2 is C(17, 6), and 2⁷ = 128.

``check`` multiplies the brackets out."""
from fractions import Fraction as F
from math import comb

PARAMS = {'k': 5}                               # C(17, k) in statement 2
ANSWER = '3'
VARIANTS = [{'k': 6}]


def solve(k=5):
    return '2, 3' if k == 6 else '3'


def check(k=5):
    one = [n for n in range(4, 40) if comb(n, 4) == 35][0] % 2 == 0
    two = comb(16, 5) + comb(16, 6) == comb(17, k)
    p = {0: F(1)}
    for _ in range(7):
        q = {}
        for e, c in p.items():
            q[e + 1] = q.get(e + 1, 0) + c
            q[e - 1] = q.get(e - 1, 0) + c / 2
        p = q
    four = sum(comb(7, r) for r in range(8)) == 256
    return ', '.join(str(i) for i, v in enumerate((one, two, p[5] == F(7, 2), four), 1) if v)
