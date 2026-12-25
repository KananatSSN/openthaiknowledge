"""ข้อ 12 — w⃗ = −(u⃗ + v⃗) and u⃗·v⃗ = −5·12·cos 60° = −30, so −(2·25 + (−30) − 144) = 124.

The product is (m u⃗ − v⃗)·w⃗. ``check`` places the triangle in coordinates."""
import math

PARAMS = {'ab': 5, 'bc': 12, 'angle': 60, 'm': 2}
ANSWER = 124
VARIANTS = [{'angle': 90}, {'m': 3}, {'ab': 4, 'bc': 7, 'angle': 120}]


def solve(ab, bc, angle, m):
    uv = -ab * bc * math.cos(math.radians(angle))
    return -(m * ab * ab + (m - 1) * uv - bc * bc)


def check(ab, bc, angle, m):
    t = math.radians(angle)
    A, B, C = (ab * math.cos(t), ab * math.sin(t)), (0.0, 0.0), (bc, 0.0)
    u, v, w = ((q[0] - p[0], q[1] - p[1]) for p, q in ((A, B), (B, C), (C, A)))
    return (m * u[0] - v[0]) * w[0] + (m * u[1] - v[1]) * w[1]
