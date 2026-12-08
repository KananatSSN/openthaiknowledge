"""The five graphs of ข้อ 12–13, as functions near the point a (shift s of the features left and right).

1: a line, with a peak to the right of a.  2: a cusp at a.  3: a corner to the left of a, smooth at a.
4: constant up to a, then bending down (a corner).  5: a jump at a.
Each entry: (function, left slope at a, right slope at a, continuous at a); the slopes are worked by hand
from the pieces (inf for the vertical tangent of the cusp).
"""

import math


def figures(a, s):
    return {
        1: (lambda x: 2 - abs(x - (a + s)), 1.0, 1.0, True),
        2: (lambda x: math.sqrt(abs(x - a)), -math.inf, math.inf, True),
        3: (lambda x: abs(x - (a - s)), 1.0, 1.0, True),
        4: (lambda x: 1.0 if x <= a else 1 - (x - a) - (x - a) ** 2, 0.0, -1.0, True),
        5: (lambda x: x if x < a else x + 1, 1.0, 1.0, False),
    }


def differentiable(a, s):
    return {k: cont and left == right and math.isfinite(left) for k, (_, left, right, cont) in figures(a, s).items()}


def differentiable_numeric(a, s, h=1e-7):
    out = {}
    for k, (f, *_rest) in figures(a, s).items():
        left = (f(a) - f(a - h)) / h
        right = (f(a + h) - f(a)) / h
        out[k] = abs(left - right) < 1e-4 and abs(left) < 1e3
    return out
