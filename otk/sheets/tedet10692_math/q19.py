"""ข้อ 19 — a = 15, b = 45, c = 26 and d = 2.

``check`` tries the numbers; n is the 135."""
from math import isqrt

PARAMS = {'n': 135}
ANSWER = 88
VARIANTS = [{'n': 60}]


def solve(n=135):
    a = next(p for p in range(2, n + 1) if isqrt(n * p) ** 2 == n * p)
    d = next(d for d in range(2, 105) if 104 % (d * d) == 0)
    return a + isqrt(n * a) + 104 // (d * d) + d


def check(n=135):
    a, b = min((a, b) for a in range(2, 200) for b in range(2, 400) if n * a == b * b)
    c, d = min((c, d) for c in range(2, 105) for d in range(2, 105) if c * d * d == 104)
    return a + b + c + d

