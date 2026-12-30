"""ข้อ 9 — From July to August.

``check`` compares the steps; h lists the heights in tenths of a centimetre."""
from fractions import Fraction

PARAMS = {'h': (1280, 1284, 1289, 1299, 1307)}
ANSWER = 1
VARIANTS = [{'h': (1280, 1284, 1289, 1309, 1317)}]


def solve(h=(1280, 1284, 1289, 1299, 1307)):
    return Fraction(max(b - a for a, b in zip(h, h[1:])), 10)


def check(h=(1280, 1284, 1289, 1299, 1307)):
    best = 0
    for k in range(4):
        if h[k + 1] / 10 > h[k] / 10 + best + 1e-6:
            best = round(h[k + 1] / 10 - h[k] / 10, 6)
    return best

