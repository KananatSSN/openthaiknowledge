"""ข้อ 4 — x = 2 + at, y = 8 − bt (a = 3, b = 2), 0 ≤ t ≤ T (T = 4): speed √(a² + b²) = √13, length T√13 = 4√13.

The answer is 4√13. ``check`` sums the chords between the endpoints of 1000 equal steps.
"""

import math

PARAMS = {"a": 3.0, "b": 2.0, "T": 4.0}
ANSWER = 4 * math.sqrt(13)
VARIANTS = [{"a": 1.0}, {"b": 0.0}, {"T": 2.0, "a": 5.0}]
TOL = 1e-9


def solve(a=3.0, b=2.0, T=4.0):
    return T * math.sqrt(a * a + b * b)


def check(a=3.0, b=2.0, T=4.0):
    pts = [(2 + a * T * i / 1000, 8 - b * T * i / 1000) for i in range(1001)]
    return sum(math.dist(p, q) for p, q in zip(pts, pts[1:]))
