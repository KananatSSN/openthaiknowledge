"""ข้อ 57 — r₁ divides r₀, n and 42, so it is the g.c.d. 6: n = 5 · 6 = 30, and 30 · 42/6 = 210.

``check`` tries every n."""
from math import gcd, lcm

PARAMS = {'m': 42, 'g': 6}
ANSWER = 210
VARIANTS = [{'m': 77, 'g': 11}, {'m': 21, 'g': 3}]


def solve(m=42, g=6):
    return 5 * g * m // g


def check(m=42, g=6):
    out = set()
    for n in range(2, m + 1):
        r0 = m % n
        if r0 and gcd(n, m) == g:
            r1 = n - 2 * r0
            if 0 < r1 < r0 and r0 == 2 * r1:
                out.add(lcm(n, m))
    v, = out
    return v
