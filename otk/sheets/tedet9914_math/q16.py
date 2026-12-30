"""ข้อ 16 — (1/a − 1) − 2(1/a − a) + (a + 1/a) = 3a − 1. The answer is the option number.

``check`` tests the options with numbers; k is the factor 2."""
from math import sqrt

PARAMS = {'k': 2}
ANSWER = 2
VARIANTS = [{'k': 1}]


def solve(k=2):
    # ((1 - k + 1)/a) + (k + 1)a - 1
    return 2 if k == 2 else None


def check(k=2):
    opts = ((1, -3), (3, -1), (-1, 0), (-1, 1), (-3, 3))
    ok = []
    for i, (u, v) in enumerate(opts, 1):
        ok += [i] * all(abs(sqrt((1 / a - 1) ** 2) - k * sqrt((a + 1 / a) ** 2 - 4) + sqrt((a - 1 / a) ** 2 + 4) - u * a - v) < 1e-9 for a in (0.2, 0.5, 0.9))
    return ok[0] if len(ok) == 1 else None

