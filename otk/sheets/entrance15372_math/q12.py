"""ข้อ 12 — D_f = (−1, 2) and R_g = [½, ∞): the common part is [½, 2).

``check`` samples both sets."""
from math import log

PARAMS = {'k': 1}                               # g(x) = 2^(x − k)
ANSWER = '2'
VARIANTS = [{'k': 0}]


def solve(k=1):
    low = 0.5 ** k
    return ', '.join(str(i) for i, (a, b) in enumerate(((0, 1.5), (0.5, 2.5), (1, 3), (1.5, 4)), 1) if a <= low and 2 <= b)


def check(k=1):
    both = []
    for i in range(-320, 321):
        v = i / 64
        in_f = v + 1 > 0 and v + 2 > 0 and 4 - v * v > 0
        in_g = v > 0 and log(v) / log(2) + k >= 0
        if in_f and in_g:
            both.append(v)
    return ', '.join(str(i) for i, (a, b) in enumerate(((0, 1.5), (0.5, 2.5), (1, 3), (1.5, 4)), 1) if all(a <= v < b for v in both))
