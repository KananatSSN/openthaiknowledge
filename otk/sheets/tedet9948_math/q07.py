"""ข้อ 7 — 3√6 + 2√6 = 5√6.

``check`` searches a and the square-free b; s is the area 54."""
from math import isqrt, sqrt

PARAMS = {'s': 54}
ANSWER = 11
VARIANTS = [{'s': 96}]


def solve(s=54):
    return isqrt(s // 6) + 2 + 6


def check(s=54):
    v = sqrt(s) + sqrt(24)
    out = [a + b for b in range(2, 60) if all(b % (k * k) for k in range(2, 8)) for a in range(1, 40) if abs(a * sqrt(b) - v) < 1e-9]
    return out[0] if len(out) == 1 else None

