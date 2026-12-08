"""ข้อ 1–2 — ทรงตันเหนือระนาบ xy ระหว่าง x = x₁, x = x₂ ใต้ผิว y² + z = c และเหนือระนาบ z = h (c = 9, h = 5, x₁ = −1, x₂ = 5).

The solid is h ≤ z ≤ c − y², which needs y² ≤ c − h: −2 ≤ y ≤ 2. The answer is the y-bound √(c − h).
``check`` scans y for the points where the surface lies above the plane.
"""

import math

PARAMS = {"c": 9.0, "h": 5.0, "x1": -1.0, "x2": 5.0}
ANSWER = 2.0
VARIANTS = [{"h": 0.0}, {"c": 13.0}, {"c": 6.0, "h": 2.0}]
TOL = 1e-4


def solve(c=9.0, h=5.0, x1=-1.0, x2=5.0):
    return math.sqrt(c - h)


def check(c=9.0, h=5.0, x1=-1.0, x2=5.0):
    n = 200000
    span = 2 * math.sqrt(c)
    ys = [-math.sqrt(c) + span * k / n for k in range(n + 1)]
    return round(max(y for y in ys if c - y * y >= h), 4)
