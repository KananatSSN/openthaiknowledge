"""ข้อ 10 — (x − 3)(x + 1)(x − 1)².

``check`` compares the values; c is the 3."""
from math import isqrt

PARAMS = {'c': 3}
ANSWER = 3
VARIANTS = [{'c': 15}]


def solve(c=3):
    # t*t - 2t - c with t = x*x - 2x; one factor is (x - 1)^2 for c = 3 only
    r = 1 + isqrt(1 + c)
    s = isqrt(1 + r)
    return abs(-2 - 1) if s * s == 1 + r and r - 2 == 1 else None


def check(c=3):
    hit = {abs(a + b + k) for a in range(-9, 10) for b in range(-9, 10) for k in range(-9, 10)
           if all((x * x - 2 * x) ** 2 - 2 * x * x + 4 * x - c == (x + a) * (x + b) * (x + k) ** 2 for x in range(5))}
    return hit.pop() if len(hit) == 1 else None

