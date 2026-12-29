"""ข้อ 17 — 1 − 2a + 6b + 5 = 0 and a² + b² = 1 give 5b² + 9b + 4 = 0: b = −1 (parallel to the Y axis) or −4/5.

``check`` scans the unit circle; the second vector is (1 − q, q), which keeps b = −1 as a root."""
from math import cos, pi, sin

PARAMS = {'q': 4}
ANSWER = -4 / 5
VARIANTS = [{'q': 3}]


def solve(q=4):
    # (q + 2)(b + 1) = (q − 2)a; squared with a² = 1 − b² and divided by b + 1
    u, v = (q + 2) ** 2, (q - 2) ** 2
    return (v - u) / (v + u)


def check(q=4):
    def dot(t):
        a, b = cos(t), sin(t)
        return (a + 1) * (a + 1 - q) + (b + 2) * (b + q)
    found, n = [], 1000
    for k in range(n):
        lo, hi = 2 * pi * (k + 0.3) / n, 2 * pi * (k + 1.3) / n
        if dot(lo) * dot(hi) < 0:
            up = dot(hi) > 0
            for _ in range(60):
                t = (lo + hi) / 2
                lo, hi = (t, hi) if (dot(t) < 0) == up else (lo, t)
            if abs(cos(lo)) > 1e-6:
                found.append(sin(lo))
    assert len(found) == 1
    return found[0]
