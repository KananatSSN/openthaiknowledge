"""ข้อ 8 — The inner numbers are remainders: the centre divides 5, 0, 5 and 10 and is larger than 4.

``check`` tests all divisors; p lists the pairs of the second figure."""
from math import gcd

PARAMS = {'p': ((6, 1), (2, 2), (8, 3), (14, 4))}
ANSWER = 5
VARIANTS = [{'p': ((8, 1), (2, 2), (10, 3), (18, 4))}]


def solve(p=((6, 1), (2, 2), (8, 3), (14, 4))):
    g = 0
    for a, r in p:
        g = gcd(g, a - r)
    return next(d for d in range(max(r for _, r in p) + 1, g + 1) if g % d == 0)


def check(p=((6, 1), (2, 2), (8, 3), (14, 4))):
    assert all(a % 4 == r for a, r in ((16, 0), (5, 1), (2, 2), (7, 3)))
    out = [d for d in range(1, 100) if all(a % d == r for a, r in p)]
    return out[0] if len(out) == 1 else None

