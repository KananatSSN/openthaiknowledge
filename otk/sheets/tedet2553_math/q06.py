"""ข้อ 6 — m = 6 · 7 and n = 6 · 3.

``check`` tries all two-digit pairs; v is the 126."""
from math import gcd

PARAMS = {'v': 126}
ANSWER = 42
VARIANTS = [{'v': 198}]


def solve(v=126):
    k = v // 6
    return min(6 * max(a, k // a) for a in range(2, k) if k % a == 0 and gcd(a, k // a) == 1)


def check(v=126):
    out = [m for m in range(10, 100) for n in range(10, m) if gcd(m, n) == 6 and m * n // gcd(m, n) == v]
    return out[0] if len(out) == 1 else None

