"""ข้อ 26 — u⃗ × j⃗ = −b i⃗ + a k⃗, so a² + b² = 4 and |u⃗|² = 4 + 4 = 8.

The middle part of u⃗ is ``m`` and the length of the product is ``d``. ``check`` scales a direction (a, b) until the product
has that length."""
import math

PARAMS = {'m': 2, 'd': 2}
ANSWER = 8
VARIANTS = [{'m': 3}, {'d': 5}, {'m': -1, 'd': 4}]


def solve(m, d):
    return d * d + m * m


def check(m, d):
    cross = lambda u, v: (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    values = []
    for angle in (0.3, 1.9, 4.0):
        lo, hi = 0.0, 100.0
        for _ in range(100):
            r = (lo + hi) / 2
            u = (r * math.cos(angle), m, r * math.sin(angle))
            lo, hi = (r, hi) if math.hypot(*cross(u, (0, 1, 0))) < d else (lo, r)
        values.append(sum(v * v for v in u))
    assert max(values) - min(values) < 1e-9
    return values[0]
