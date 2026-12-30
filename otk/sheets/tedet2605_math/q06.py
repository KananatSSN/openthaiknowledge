"""ข้อ 6 — a = 3k² with k = 12.

``check`` tests all the numbers; p is the 3."""
from math import sqrt

PARAMS = {'p': 3}
ANSWER = 432
VARIANTS = [{'p': 2}]


def solve(p=3):
    return next(p * k * k for k in range(1, 30) if 400 < p * k * k < 500)


def check(p=3):
    out = [a for a in range(401, 500) if abs(sqrt(a / p) - round(sqrt(a / p))) < 1e-9]
    return out[0] if len(out) == 1 else None

