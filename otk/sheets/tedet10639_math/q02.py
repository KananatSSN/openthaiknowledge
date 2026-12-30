"""ข้อ 2 — 3√5 + 8√2 − 2√5 − 3√2.

``check`` searches whole a and b; n is the 128."""
from math import isqrt, sqrt

PARAMS = {'n': 128}
ANSWER = 6
VARIANTS = [{'n': 162}]


def solve(n=128):
    return isqrt(n // 2) - 3 + 3 - 2


def check(n=128):
    v = sqrt(45) + sqrt(n) - sqrt(20) - sqrt(18)
    out = [a + b for a in range(-20, 21) for b in range(-20, 21) if abs(a * sqrt(2) + b * sqrt(5) - v) < 1e-9]
    return out[0] if len(out) == 1 else None

