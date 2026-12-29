"""ข้อ 5 — term 9 has 2(n − 8) − 8 = 0, so n = 12; x¹⁵ comes from C(12, 3)/2³.

``check`` multiplies the bracket out term by term."""
from fractions import Fraction as F
from math import comb

PARAMS = {'term': 9, 'power': 15}
ANSWER = 27.5
VARIANTS = [{'power': 18}, {'term': 7, 'power': 12}]


def solve(term=9, power=15):
    n = 3 * (term - 1) // 2
    k = (2 * n - power) // 3
    return F(comb(n, k), 2 ** k)


def check(term=9, power=15):
    for n in range(1, 30):
        p = {0: F(1)}
        for _ in range(n):
            q = {}
            for e, c in p.items():
                q[e + 2] = q.get(e + 2, 0) + c
                q[e - 1] = q.get(e - 1, 0) + c / 2
            p = q
        falling = sorted(p, reverse=True)       # terms in order of the expansion
        if len(falling) >= term and falling[term - 1] == 0:
            return p[power]
