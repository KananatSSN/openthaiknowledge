"""ข้อ 8 — (y − 2)² = 16(x + 1), focus (3, 2); the line through it with slope −2/3 meets the Y axis at 4.

The parabola is y² − ey − fx − g = 0 and the given line px − qy + 5 = 0. ``check`` finds the focus from its equal
distances to the curve and the directrix, then solves for the intercept from the right angle."""
from math import hypot

PARAMS = {'e': 4, 'f': 16, 'g': 12, 'p': 3, 'q': 2}
ANSWER = 4
VARIANTS = [{'g': 28}, {'p': 1, 'q': 1}]


def solve(e=4, f=16, g=12, p=3, q=2):
    k = e / 2
    h = -(g + k * k) / f
    return k + (h + f / 4) * q / p


def check(e=4, f=16, g=12, p=3, q=2):
    def curve(y):
        return (y * y - e * y - g) / f, y
    vx, vy = curve(e / 2)
    lo, hi = 0.0, 100.0                 # distance from the vertex to the focus
    X, Y = curve(e / 2 + 5)
    for _ in range(100):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if hypot(X - vx - c, Y - vy) > X - vx + c else (lo, c)
    fx = vx + lo
    # (fx, vy - b) is at right angles to (q, p)
    return vy + fx * q / p
