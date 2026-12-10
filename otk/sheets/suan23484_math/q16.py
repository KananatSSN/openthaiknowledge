"""ข้อ 16 — triangle MDC is half the 28 × 14 rectangle (196); each circle's centre lies on a side of it, so half of each circle (77 in all
… 2 × ½ × (22/7) × 49 = 154) is inside: 196 − 154 = 42.

The answer is the shaded area with π = 22/7. ``check`` counts grid points with numpy and rescales π."""

from fractions import Fraction

PARAMS = {'r': 7}
ANSWER = 42
VARIANTS = [{'r': 14}, {'r': 21}, {'r': 28}]
TOL = 0.2
NOTE = 'M is the midpoint of the top side and D, C the bottom corners.'


def solve(r=7):
    v = Fraction(4 * r * 2 * r, 2) - Fraction(22, 7) * r * r
    return int(v) if v.denominator == 1 else float(v)


def check(r=7):
    import math
    import numpy as np
    W, H = 4 * r, 2 * r
    g = 1601
    xs, ys = np.linspace(0, W, 2 * g), np.linspace(0, H, g)
    X, Y = np.meshgrid(xs, ys)
    tri = (Y <= X * H / (W / 2)) & (Y <= (W - X) * H / (W / 2))      # D (0,0), C (W,0), M (W/2, H)
    circ = ((X - r) ** 2 + (Y - r) ** 2 <= r * r) | ((X - 3 * r) ** 2 + (Y - r) ** 2 <= r * r)
    inside = (tri & circ).mean() * W * H * (22 / 7) / math.pi
    v = W * H / 2 - inside
    return round(float(v), 1)
