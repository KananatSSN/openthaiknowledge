"""ข้อ 10 — The product of the roots is −1.

``check`` computes the roots for several k; c is the 1."""
from math import sqrt

PARAMS = {'c': 1}
ANSWER = 1
VARIANTS = [{'c': 6}]


def solve(c=1):
    return abs(-c)


def check(c=1):
    out = set()
    for k in (-3, 0, 2, 7):
        d = sqrt(k * k + 4 * c)
        out.add(round(abs((k + d) / 2 * (k - d) / 2), 9))
    return out.pop() if len(out) == 1 else None

