"""ข้อ 44 — x² − 4 = 5 with x > 2, and log₃ x = 1: both sets are {3}.

``check`` tests quarters."""
from math import log

PARAMS = {'k': 5}                               # log k in (1)
ANSWER = '1'
VARIANTS = [{'k': 12}]


def solve(k=5):
    return '1' if (k + 4) ** 0.5 == 3 else '2'


def check(k=5):
    xs = [i / 4 for i in range(1, 200)]
    A = {x for x in xs if x > 2 and abs(log(x - 2) + log(x + 2) - log(k)) < 1e-9}
    B = {x for x in xs if abs(log(4, 3) * log(5, 4) * log(x, 5) - 1) < 1e-9}
    return ', '.join(str(i) for i, t in enumerate((A == B, not A & B, A < B, B < A), 1) if t)
