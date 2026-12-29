"""ข้อ 50 — BA = (det A − 1)I, and det(BA) = 0, so det A = 1.

``check`` tries whole numbers d with the determinant of dI − I written out."""
from itertools import permutations

PARAMS = {'k': 1}                               # A(adj A) − BA = kI
ANSWER = 1
VARIANTS = [{'k': 2}, {'k': -3}]


def solve(k=1):
    return k


def check(k=1):
    def det(M):
        out = 0
        for p in permutations(range(4)):
            t = (-1) ** sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4))
            for i in range(4):
                t *= M[i][p[i]]
            out += t
        return out
    d, = [d for d in range(-20, 21) if det([[(d - k) * (i == j) for j in range(4)] for i in range(4)]) == 0]
    return d
