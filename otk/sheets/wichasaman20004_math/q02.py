"""ข้อ 2 — 3 + 2√2 = (1 + √2)², so the root is 1 + √2.

The answer is (p, q) with √(s + 2√t) = √p + √q, p > q. ``solve`` solves p + q = s, pq = t; ``check`` searches
pairs and compares numerically."""

import math

PARAMS = {'s': 3, 't': 2}
ANSWER = (2, 1)
VARIANTS = [{'s': 5, 't': 6}, {'s': 7, 't': 10}, {'s': 12, 't': 35}]


def solve(s=3, t=2):
    r = math.isqrt(s * s - 4 * t)
    assert r * r == s * s - 4 * t
    return ((s + r) // 2, (s - r) // 2)


def check(s=3, t=2):
    v = math.sqrt(s + 2 * math.sqrt(t))
    hits = [(p, q) for p in range(1, 100) for q in range(0, p) if abs(math.sqrt(p) + math.sqrt(q) - v) < 1e-12]
    return hits[0] if len(hits) == 1 else None
