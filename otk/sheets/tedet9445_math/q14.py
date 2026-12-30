"""ข้อ 14 — x − 1/x = −6, so x² + 1/x² = 36 + 2.

``check`` computes with the roots; b is the 6."""
from math import sqrt

PARAMS = {'b': 6}
ANSWER = 38
VARIANTS = [{'b': 4}]


def solve(b=6):
    return b * b + 2


def check(b=6):
    out = {round(x * x + 1 / (x * x), 6) for x in ((-b + sqrt(b * b + 4)) / 2, (-b - sqrt(b * b + 4)) / 2)}
    return out.pop() if len(out) == 1 else None

