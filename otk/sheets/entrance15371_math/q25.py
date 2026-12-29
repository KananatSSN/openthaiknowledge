"""ข้อ 25 — the powers are 40 − 6k: k = 7 and k = 6, so 120 · (−½)⁷ over 210 · (−½)⁶.

``check`` multiplies the ten brackets out."""
from fractions import Fraction as F
from math import comb

PARAMS = {'c': 2}                               # −1/(cx²)
ANSWER = F(-2, 7)
VARIANTS = [{'c': 1}, {'c': 4}]


def solve(c=2):
    return F(comb(10, 7), comb(10, 6)) * F(-1, c)


def check(c=2):
    p = {0: F(1)}
    for _ in range(10):
        q = {}
        for e, v in p.items():
            q[e + 4] = q.get(e + 4, 0) + v
            q[e - 2] = q.get(e - 2, 0) - v / c
        p = q
    return p[-2] / p[4]
