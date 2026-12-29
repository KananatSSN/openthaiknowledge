"""ข้อ 59 — The square |x| + |y| ≤ 2√2 touches |xy| = 2 at the midpoints of its sides and has side 4.

The printed key gives 2√2, the square with sides parallel to the axes and corners on the curve. ``check`` tries tilted and
shifted squares."""
from math import cos, pi, sin, sqrt

PARAMS = {'c': 2}
ANSWER = 4
VARIANTS = [{'c': 8}]
TOL = 1e-3


def solve(c=2):
    return 2 * sqrt(2 * c)


def check(c=2):
    best = 0
    for deg in range(0, 46, 5):
        u, v = cos(deg * pi / 180), sin(deg * pi / 180)
        for px, py in ((0, 0), (0.1, 0), (0, 0.1), (0.1, 0.1), (0.5, 0.2)):
            lo, hi = 0.0, 10.0 * sqrt(c)
            for _ in range(30):
                s = (lo + hi) / 2
                fits = True
                for k in range(-10, 11):
                    for a, b in ((s / 2, s * k / 20), (-s / 2, s * k / 20), (s * k / 20, s / 2), (s * k / 20, -s / 2)):
                        if abs((px + a * u - b * v) * (py + a * v + b * u)) > c * (1 + 1e-9):
                            fits = False
                lo, hi = (s, hi) if fits else (lo, s)
            best = max(best, lo)
    return best
