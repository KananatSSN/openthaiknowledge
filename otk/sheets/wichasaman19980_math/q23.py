"""ข้อ 23 — α = 5π/6 on the circle of radius 2, so A = β = 5π/3 and cos α + sin β = −√3/2 − √3/2 = −√3.

The first arc runs from (R, 0) to (x, y) with y > 0. ``check`` measures the arc as a polyline."""
import math

PARAMS = {'R': 2, 'x': -math.sqrt(3)}
ANSWER = -math.sqrt(3)
VARIANTS = [{'x': -1}, {'R': 3, 'x': 1}, {'x': 0}]
TOL = 1e-5


def solve(R=2, x=-math.sqrt(3)):
    alpha = math.acos(x / R)
    return math.cos(alpha) + math.sin(R * alpha)


def check(R=2, x=-math.sqrt(3)):
    n = 4000
    end = math.atan2(math.sqrt(R * R - x * x), x)
    pts = [(R * math.cos(end * i / n), R * math.sin(end * i / n)) for i in range(n + 1)]
    arc = sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
    return x / R + math.sin(arc)                 # on the unit circle the angle equals the arc
