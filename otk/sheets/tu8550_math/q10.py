"""ข้อ 10 — dividing by x² and putting t = x − 1/x gives 6t² − 25t + 24 = 0, t = 8/3 or 3/2, so x = 3, −1/3, 2, −1/2: |a| + … = 35/6.

The answer is the sum of absolute values. ``check`` uses numpy's roots."""

PARAMS = {'c': (6, -25, 12, 25, 6)}
ANSWER = 35 / 6
VARIANTS = [{'c': (1, -3, 0, 3, 1)}, {'c': (1, -2, -5, 2, 1)}, {'c': (2, -5, -2, 5, 2)}]
TOL = 1e-9
NOTE = 'Variants keep the anti-palindromic shape (a, b, c, −b, a).'


def solve(c=(6, -25, 12, 25, 6)):
    import math
    a, b, cc = c[0], c[1], c[2]
    # a(t^2 + 2) + b t + cc = 0
    A2, B2, C2 = a, b, cc + 2 * a
    d = B2 * B2 - 4 * A2 * C2
    tot = 0.0
    for sg in (1, -1):
        t = (-B2 + sg * math.sqrt(d)) / (2 * A2)
        r = math.sqrt(t * t + 4)
        tot += abs((t + r) / 2) + abs((t - r) / 2)
    return tot


def check(c=(6, -25, 12, 25, 6)):
    import numpy as np
    return float(sum(abs(r) for r in np.roots(list(c))))
