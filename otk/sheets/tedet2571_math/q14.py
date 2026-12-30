"""ข้อ 14 — d divides the differences 1253 and 895, so d = 179.

``check`` divides by every d; a is the 1050."""
from math import gcd

PARAMS = {'a': 1050}
ANSWER = 334
VARIANTS = [{'a': 873}]


def solve(a=1050):
    g = gcd(2303 - a, 1408 - a)
    return g + a % g


def check(a=1050):
    out = [d + a % d for d in range(2, 3000) if a % d == 2303 % d == 1408 % d]
    return out[0] if len(out) == 1 else None

