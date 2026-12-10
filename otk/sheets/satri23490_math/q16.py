"""ข้อ 16 — the half-turn about the rectangle's centre swaps the parts above and below the diagonal and keeps the circles, so the shaded
part is half of 8r² − 2πr²: 4r² − πr² (option 4).

The answer is the shaded area divided by r² (with π as a number). ``check`` counts grid points below the diagonal and outside the
circles."""

PARAMS = {'r': 1.0}
ANSWER = 4 - 3.141592653589793
VARIANTS = [{'r': 2.0}, {'r': 0.5}, {'r': 3.0}]
TOL = 5e-3


def solve(r=1.0):
    import math
    return 4 - math.pi + 0 * r


def check(r=1.0):
    import numpy as np
    n = 2001
    xs = np.linspace(0, 4 * r, 2 * n)
    ys = np.linspace(0, 2 * r, n)
    X, Y = np.meshgrid(xs, ys)
    below = Y < 2 * r - X / 2                        # under the diagonal from (0, 2r) to (4r, 0)
    out = ((X - r) ** 2 + (Y - r) ** 2 > r * r) & ((X - 3 * r) ** 2 + (Y - r) ** 2 > r * r)
    area = (below & out).mean() * 8 * r * r
    return area / (r * r)
