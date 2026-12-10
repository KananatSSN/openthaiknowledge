"""ข้อ 4 — y″ − 100y = x²e^{10x} + sin 3x: the roots are ±10, so 10 is a simple root and 3i is not:
y_p = x(Ax² + Bx + C)e^{10x} + D cos 3x + E sin 3x.

The answer gives, per forcing piece (x²e^{10x}, sin 3x), the lowest and highest power of x in y_p: ((1, 3), (0, 0)) (buu73255
``_form``: ``solve`` counts the root among ±√(−q), ``check`` measures its multiplicity on numpy's polynomial).
"""

import cmath

import numpy as np

from otk.sheets.buu73255_math import _form

PARAMS = {"q": -100.0}
PIECES = ((2, 10.0), (0, 3j))
ANSWER = ((1, 3), (0, 0))
VARIANTS = [{"q": -9.0}, {"q": 9.0}, {"q": -4.0}]
NOTE = "Recorded per forcing piece as the lowest and highest power of x in its part of y_p."


def solve(q=-100.0):
    r = cmath.sqrt(-q)
    return _form.solve((r, -r), PIECES)


def check(q=-100.0):
    return _form.check(tuple(np.roots([1.0, 0.0, q])), PIECES)
