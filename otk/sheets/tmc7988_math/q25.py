"""ข้อ 25 — x = 4/(√20 + √22)² = 2/(21 + 2√110) = 42 − 4√110, so a + b + c = 156.

``check`` solves the equation by halving and compares; p and q are the 20 and 22."""
from math import isqrt, sqrt

PARAMS = {'p': 20, 'q': 22}
ANSWER = 156
VARIANTS = [{'p': 6, 'q': 8}]


def solve(p=20, q=22):
    # x = 4(√q − √p)²/(q − p)² with q − p = 2: x = p + q − 2√(pq)
    c, k = p * q, 1
    for d in range(isqrt(c), 1, -1):
        if c % (d * d) == 0:
            c, k = c // (d * d), k * d
    return p + q + 2 * k + c


def check(p=20, q=22):
    lo, hi = 0.0, 4.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if sqrt(p * x) + sqrt(q * x) < 2 else (lo, x)
    found = [(a, b, c) for c in range(2, 200) if all(c % (d * d) for d in range(2, 15))
             for b in range(1, 13) for a in (round(x + b * sqrt(c)),) if abs(a - b * sqrt(c) - x) < 1e-9]
    assert len(found) == 1
    return sum(found[0])

