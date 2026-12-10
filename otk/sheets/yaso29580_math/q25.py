"""ข้อ 1.25 — y = 5 + 4x − x² meets the x-axis at −1 and 5 and turns at (2, 9): the area is 6·9/2 = 27.

The answer is the area for y = c + bx − x². ``check`` uses numpy roots and the shoelace formula."""

from fractions import Fraction

PARAMS = {'b': 4, 'c': 5}
ANSWER = 27
VARIANTS = [{'c': 12}, {'b': 2, 'c': 8}, {'b': 6, 'c': 7}]
TOL = 1e-6


def solve(b=4, c=5):
    import math
    h = Fraction(b, 2)
    top = c + b * h - h * h
    w = 2 * math.sqrt(top)
    v = w * float(top) / 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(b=4, c=5):
    import numpy as np
    r = sorted(np.roots([-1, b, c]).real)
    xs = np.linspace(r[0], r[1], 100001)
    ys = c + b * xs - xs * xs
    i = int(ys.argmax())
    P = [(r[0], 0.0), (r[1], 0.0), (xs[i], ys[i])]
    v = abs(sum(P[j][0] * P[(j + 1) % 3][1] - P[(j + 1) % 3][0] * P[j][1] for j in range(3))) / 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
