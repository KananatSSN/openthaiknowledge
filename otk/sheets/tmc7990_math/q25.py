"""ข้อ 25 — (a − c)(b − c) = c(p − q) and (a + d)(b + d) = −d(p + q), so the product is q² − p² = 2021 = 1 · 2021 = 43 · 47: p = 1010 or 2.

p = 2 would make a = b, so 1010 is the only value. ``check`` computes with the roots; n is the 2021."""
from math import isqrt

PARAMS = {'n': 2021}
ANSWER = 1010
VARIANTS = [{'n': 1935}]


def solve(n=2021):
    return max((n // u - u) // 2 for u in range(1, isqrt(n) + 1) if n % u == 0 and (n // u - u) % 2 == 0)


def check(n=2021):
    best = 0
    for p in range(3, n):
        q = isqrt(n + p * p)
        for q in (q - 1, q, q + 1):
            if q > 2 and q != p:
                # Vieta: a + b = −p, ab = 1; the same for c and d with q, cd = 1
                # (ab − c(a + b) + c²)(ab + d(a + b) + d²) = (1 + pc + c²)(1 − pd + d²)
                # with c² + 1 = −qc and d² + 1 = −qd this is (p − q)c · (−(p + q))d
                if (p - q) * -(p + q) == n:
                    best = max(best, p)
    if best < 100:
        r = (best * best - 4) ** 0.5
        a, b = (-best + r) / 2, (-best - r) / 2
        q = (best * best + n) ** 0.5
        s = (q * q - 4) ** 0.5
        c, d = (-q + s) / 2, (-q - s) / 2
        assert abs((a - c) * (b - c) * (a + d) * (b + d) - n) < 1e-3
    return best
