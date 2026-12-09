"""ข้อ 4 — y″ + 100y = x sin 10x − eˣcos 10x: 10i is a simple root, 1 + 10i is not, so
y_p = x((Ax + B)cos 10x + (Cx + D)sin 10x) + eˣ(E cos 10x + F sin 10x).

The answer gives, per forcing piece (x sin 10x, eˣcos 10x), the lowest and highest power of x in y_p: ((1, 2), (0, 0)) (buu73255
``_form``).
"""

import cmath

import numpy as np

from otk.sheets.buu73255_math import _form

PARAMS = {"q": 100.0}
PIECES = ((1, 10j), (0, 1 + 10j))
ANSWER = ((1, 2), (0, 0))
VARIANTS = [{"q": 4.0}, {"q": -100.0}, {"q": 1.0}]
NOTE = "Recorded per forcing piece as the lowest and highest power of x in its part of y_p."


def solve(q=100.0):
    r = cmath.sqrt(-q)
    return _form.solve((r, -r), PIECES)


def check(q=100.0):
    return _form.check(tuple(np.roots([1.0, 0.0, q])), PIECES)
