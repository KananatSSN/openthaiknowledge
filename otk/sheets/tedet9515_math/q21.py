"""ข้อ 21 — a² − 5a + 1 = 0: A = 1, C = 5 and B = D = 3.

``check`` computes with decimals; k is the 4 at the end of the long expression."""
from math import sqrt

PARAMS = {'k': 4}
ANSWER = 12
VARIANTS = [{'k': 6}]


def solve(k=4):
    return 1 + 5 + 2 * (k - 1)


def check(k=4):
    out = set()
    for s in (1, -1):
        a = (5 + s * sqrt(21)) / 2
        b = a ** 5 - 8 * a ** 4 + 16 * a ** 3 - 2 * a * a - 5 * a + k
        out.add(round(-a * a + 5 * a + 1 / a + a + 2 * b, 6))
    return out.pop() if len(out) == 1 else None

