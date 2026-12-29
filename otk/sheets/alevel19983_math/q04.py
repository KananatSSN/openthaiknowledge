"""ข้อ 4 — |z − i|² = 4 − 2√3 sin θ < 1 needs sin θ > √3/2, so π/3 < θ < 2π/3.

The answer gives the two ends in degrees; the parameters are |z|² and the squared distance.
``check`` halves the interval from 0° to 90°."""
import cmath
import math

PARAMS = {'r2': 3, 'd2': 1}
ANSWER = (60, 120)
VARIANTS = [{'r2': 2}, {'r2': 1}, {'d2': 2}]


def solve(r2=3, d2=1):
    t = math.degrees(math.asin((r2 + 1 - d2) / (2 * math.sqrt(r2))))
    return (t, 180 - t)


def check(r2=3, d2=1):
    def inside(t):
        return abs(cmath.rect(math.sqrt(r2), math.radians(t)) - 1j) ** 2 < d2
    ends = []
    for out in (0.0, 180.0):
        a, b = out, 90.0
        for _ in range(80):
            mid = (a + b) / 2
            a, b = (a, mid) if inside(mid) else (mid, b)
        ends.append(a)
    return tuple(ends)
