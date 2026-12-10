"""ข้อ 2 — x = t + p, y = √(t − 1) + q (p = 2, q = 5): t = x − p, so y = √(x − p − 1) + q, a half-parabola starting at
(p + 1, q) = (3, 5) (t = 1) and passing (p + 5, q + 2) = (7, 7).

A sketch with no printed answer; recorded as (start point, the point at t = 5). ``check`` samples the curve and finds where
y is least.
"""

import math

PARAMS = {"p": 2.0, "q": 5.0}
ANSWER = ((3.0, 5.0), (7.0, 7.0))
VARIANTS = [{"p": 0.0}, {"q": -1.0}, {"p": -3.0, "q": 2.0}]
TOL = 1e-9
NOTE = "A sketch, with no printed answer; recorded as the key features that fix it."


def solve(p=2.0, q=5.0):
    return ((p + 1, q), (p + 5, q + 2))


def check(p=2.0, q=5.0):
    pts = [(t + p, math.sqrt(t - 1) + q) for t in [1 + k / 1000 for k in range(4001)]]
    start = min(pts, key=lambda xy: xy[1])
    at5 = next(xy for xy in pts if abs(xy[0] - (5 + p)) < 1e-9)
    return (start, at5)
