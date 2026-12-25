"""ข้อ 12 — x√2 + √(x² + 3) = 4 gives x² − 8√2x + 13 = 0 and x = 4√2 − √19: 4 + 2 − 1 + 19 = 24.

``v`` and ``c`` are the 2 and 3. ``check`` finds x by bisection and looks for whole numbers and primes that fit it."""
import math

PARAMS = {'v': 2, 'c': 3}
ANSWER = 24
VARIANTS = [{'c': 1}, {'c': 7}, {'v': 3, 'c': 2}]


def solve(v, c):
    w = v * v
    d = w * w + c                                         # x = w√2 − √(w² + c)
    assert all(d % p for p in range(2, d)) and w * w >= c
    return w + 2 - 1 + d


def check(v, c):
    lo, hi = 0.0, 100.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if math.sqrt(x * math.sqrt(2) + math.sqrt(x * x + c)) < v else (lo, x)
    roots = {p: math.sqrt(p) for p in range(2, 100) if all(p % q for q in range(2, p))}
    out = {a + p + b + q for p, r in roots.items() for q, s in roots.items() if p < q
           for a in range(-12, 13) for b in range(-12, 13) if a and b and abs(a * r + b * s - lo) < 1e-10}
    return out.pop() if len(out) == 1 else None
