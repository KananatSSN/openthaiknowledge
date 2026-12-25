"""ข้อ 19 — from the focus (4, 0) to the centre (6, 0) is 2, and the radius √2: tangents at 45° touch at (5, ±1).

``p`` is the 16, ``h`` the 6 and ``r2`` the 2. The answer lists the points, the upper one first. ``check`` turns the line by bisection."""
import math

PARAMS = {'p': 16, 'h': 6, 'r2': 2}
ANSWER = ((5, 1), (5, -1))
VARIANTS = [{'h': 9}, {'p': 4, 'h': 5, 'r2': 8}, {'h': -1, 'r2': 9}]


def solve(p, h, r2):
    x = r2 / (h - p / 4)                                  # the foot is this far from the centre, towards the focus
    y = math.sqrt(r2 - x * x)
    return (h - x, y), (h - x, -y)


def check(p, h, r2):
    f = p / 4
    lo, hi = 0.0, math.pi / 2
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if abs(h - f) * math.sin(t) < math.sqrt(r2) else (lo, t)
    # the foot from the centre to the line through (f, 0) at the angle lo
    k = (h - f) * math.cos(lo)
    x, y = f + k * math.cos(lo), abs(k) * math.sin(lo)
    return (x, y), (x, -y)
