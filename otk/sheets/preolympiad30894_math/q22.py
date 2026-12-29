"""ข้อ 22 — 5√2 − 4√2 = √2, so a + b = 1 + 2 = 3.

√m − √n with the same square-free part. ``check`` matches the decimal value."""
import math

PARAMS = {'m': 50, 'n': 32}
ANSWER = 3
VARIANTS = [{'n': 8}, {'m': 75, 'n': 27}, {'m': 80, 'n': 5}]


def solve(m=50, n=32):
    def simplify(v):
        k = max(k for k in range(1, v + 1) if v % (k * k) == 0)
        return k, v // (k * k)

    (p, b), (q, c) = simplify(m), simplify(n)
    assert b == c
    return p - q + b


def check(m=50, n=32):
    target = math.sqrt(m) - math.sqrt(n)
    free = [b for b in range(2, 60) if all(b % (d * d) for d in range(2, 8))]
    return next(a + b for b in free for a in range(1, 30) if abs(a * math.sqrt(b) - target) < 1e-9)
