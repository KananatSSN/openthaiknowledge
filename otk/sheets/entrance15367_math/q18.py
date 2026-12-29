"""ข้อ 18 — (a + c)² − b² = 2ac(1 + cos B) = 30.

``check`` builds triangles with that angle and solves for c."""
from math import sqrt

PARAMS = {'cos': 0.25, 'k': 30}
ANSWER = 12
VARIANTS = [{'cos': 0.5}, {'k': 45}]


def solve(cos=0.25, k=30):
    return k / (2 * (1 + cos))


def check(cos=0.25, k=30):
    a, out = 3.0, []
    for a in (3.0, 4.0):
        lo, hi = 0.0, 100.0
        for _ in range(200):
            c = (lo + hi) / 2
            b = sqrt(a * a + c * c - 2 * a * c * cos)
            lo, hi = (c, hi) if (a + b + c) * (a - b + c) < k else (lo, c)
        out.append(round(a * lo, 9))
    assert out[0] == out[1]
    return out[0]
