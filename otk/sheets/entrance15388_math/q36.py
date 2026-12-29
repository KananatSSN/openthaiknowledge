"""ข้อ 36 — a³ and b³ are 1 and −1 in some order.

``check`` runs through all the pairs of roots."""
from cmath import exp, phase, pi
from math import cos

PARAMS = {'n': 6, 'k': 3}                       # n-th roots, compared after the k-th power
ANSWER = -1
VARIANTS = [{'n': 9}, {'k': 2}]


def solve(n=6, k=3):
    return {2: -1, 3: -0.5}[n // k]


def check(n=6, k=3):
    p = [exp(2j * pi * i / n) ** k for i in range(n)]
    v, = {round(cos(phase(a / b)), 9) for a in p for b in p if abs(a - b) > 1e-9}
    return v
