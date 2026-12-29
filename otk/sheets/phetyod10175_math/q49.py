"""ข้อ 49 — Σcos(x + y) = 2√2 and Σcos(x − y) = (8 − 3)/2, so the sum of products is 5/4 + √2 and a + b = 9/4.

``check`` builds angles that satisfy the condition; k2 is the square of the common value."""
from math import acos, atan2, cos, hypot, sin, sqrt

PARAMS = {'k2': 8}
ANSWER = 9 / 4
VARIANTS = [{'k2': 2}]


def solve(k2=8):
    return (k2 - 3) / 4 + sqrt(k2) / 2 / sqrt(2)


def check(k2=8):
    k, t = sqrt(k2), 0.1
    u, v = k - cos(t), -sin(t)
    turn, half = atan2(v, u), acos(hypot(u, v) / 2)
    # angles measured from s = x + y + z
    s = -(t + 2 * turn) / 2
    x, y, z = s + t, s + turn + half, s + turn - half
    assert abs(sin(x) + sin(y) + sin(z) - k * sin(x + y + z)) < 1e-9
    assert abs(cos(x) + cos(y) + cos(z) - k * cos(x + y + z)) < 1e-9
    pairs = ((x, y), (y, z), (z, x))
    a, b = sum(cos(p - q) for p, q in pairs) / 2, sum(cos(p + q) for p, q in pairs) / 2 / sqrt(2)
    assert abs(sum(cos(p) * cos(q) for p, q in pairs) - a - b * sqrt(2)) < 1e-9
    return a + b
