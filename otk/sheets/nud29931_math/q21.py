"""ข้อ 21 — concentric circles of radius 1, 4, 7, 10; shaded from radius 1 to 7: (49 − 1)/100 = 12/25 (option 1).

The answer is the fraction. ``check`` counts grid points.
"""

from fractions import Fraction

PARAMS = {"r": (1, 4, 7, 10), "shade": (0, 2)}
ANSWER = 12 / 25
VARIANTS = [{"shade": (1, 2)}, {"r": (2, 4, 6, 8)}, {"shade": (0, 3)}]
TOL = 1e-3


def solve(r=(1, 4, 7, 10), shade=(0, 2)):
    return float(Fraction(r[shade[1]] ** 2 - r[shade[0]] ** 2, r[-1] ** 2))


def check(r=(1, 4, 7, 10), shade=(0, 2)):
    R = r[-1]
    N = 800
    h = 2 * R / N
    inside = hit = 0
    for i in range(N):
        x = -R + (i + 0.5) * h
        for j in range(N):
            y = -R + (j + 0.5) * h
            d = x * x + y * y
            if d <= R * R:
                inside += 1
                hit += r[shade[0]] ** 2 < d <= r[shade[1]] ** 2
    return hit / inside
