"""ข้อ 4 — y″ + 9y = x cos 3x + sin 3x: the roots ±3i make 3i a simple root, so y_p = x((Ax + B)cos 3x + (Cx + D)sin 3x).

The answer gives, per forcing piece (x cos 3x, sin 3x), the lowest and highest power of x in y_p: ((1, 2), (1, 1)) (buu73255
``_form``).
"""

import cmath

import numpy as np

from otk.sheets.buu73255_math import _form

PARAMS = {"q": 9.0}
PIECES = ((1, 3j), (0, 3j))
ANSWER = ((1, 2), (1, 1))
VARIANTS = [{"q": 4.0}, {"q": -9.0}, {"q": 1.0}]
NOTE = "Recorded per forcing piece as the lowest and highest power of x in its part of y_p."


def solve(q=9.0):
    r = cmath.sqrt(-q)
    return _form.solve((r, -r), PIECES)


def check(q=9.0):
    return _form.check(tuple(np.roots([1.0, 0.0, q])), PIECES)
