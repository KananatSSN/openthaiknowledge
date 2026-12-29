"""ข้อ 18 — each fraction is 1/(1 + r) = 2.

``check`` writes sequences out for many ratios."""
from fractions import Fraction as F

PARAMS = {'k': 2}
ANSWER = F(-1, 2)
VARIANTS = [{'k': 4}, {'k': F(1, 3)}]


def solve(k=2):
    return F(1) / k - 1


def check(k=2):
    for r in (F(i, 4) for i in range(-20, 21) if i not in (0, -4)):
        a = [3 * r ** i for i in range(8)]
        if all(sum(a[i] / (a[i] + a[i + 1]) for i in range(n)) == k * n for n in range(1, 8)):
            return r
