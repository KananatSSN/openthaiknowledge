"""ข้อ 50 — One angle twice another: (n + 2)² = n(n + n + 1) gives n = 4, sides 4, 5, 6 and perimeter 15.

``check`` finds θ from sin 2θ/sin θ and tests sin 3θ/sin θ; the extra lengths are d and e."""
from math import acos, sin

PARAMS = {'d': 2, 'e': 1}
ANSWER = 15
VARIANTS = [{'d': 4, 'e': 2}]


def solve(d=2, e=1):
    n = next(n for n in range(1, 1000) if (n + d) ** 2 == n * (2 * n + e))
    return 3 * n + d + e


def check(d=2, e=1):
    hits = []
    for n in range(1, 1000):
        if n + d < 2 * n:
            t = acos((n + d) / (2 * n))
            if abs(sin(3 * t) / sin(t) - (n + e) / n) < 1e-9:
                hits.append(3 * n + d + e)
    assert len(hits) == 1
    return hits[0]
