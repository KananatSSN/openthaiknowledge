"""ข้อ 6 — The logarithms cancel, x = 0, and y = (5 − √17 + 4 + √17)/3 = 3, so (y − x)/(y + x) = 1.

``check`` evaluates both numbers for several a."""
from math import log10, sqrt

PARAMS = {'k': 1}                               # the last term is log k(a + 3)
ANSWER = 1
VARIANTS = [{'k': 10}]


def solve(k=1):
    x, y = {1: 0, 10: 1}[k], 3
    return (y - x) / (y + x)


def check(k=1):
    y = (sqrt(42 - 10 * sqrt(17)) + sqrt(33 + sqrt(1088))) / 3
    out = []
    for a in (0.5, 2, 9):
        x = log10(a) - log10(a * a + a) + log10(a * a + 3 * a + 2) - log10(a * a + 5 * a + 6) + log10(k * (a + 3))
        out.append((y - x) / (y + x))
    assert max(out) - min(out) < 1e-9
    return out[0]
