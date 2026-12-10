"""ข้อ 2 — กราฟของ y = x² + p x + q (p = −6, q = 5): an upward parabola with y-intercept (0, q) = (0, 5), vertex (3, −4) and
x-intercepts 1, 5.

The answer is (y-intercept, vertex, x-intercepts) = (5, (3, −4), (1, 5)). ``check`` samples the curve and fits/roots with
numpy.
"""

import math

import numpy as np

PARAMS = {"p": -6.0, "q": 5.0}
ANSWER = (5.0, (3.0, -4.0), (1.0, 5.0))
VARIANTS = [{"p": 2.0}, {"q": -3.0}, {"p": -1.0, "q": -6.0}]
TOL = 1e-8
NOTE = "A sketch; recorded as the key features the item names (intercepts, vertex, corner or jump)."


def solve(p=-6.0, q=5.0):
    xv = -p / 2
    disc = p * p - 4 * q
    roots = () if disc < 0 else ((-p - math.sqrt(disc)) / 2, (-p + math.sqrt(disc)) / 2)
    return (q, (xv, q - p * p / 4), roots)


def check(p=-6.0, q=5.0):
    xs = np.linspace(-5, 5, 11)
    c = np.polyfit(xs, xs ** 2 + p * xs + q, 2)
    xv = -c[1] / (2 * c[0])
    roots = np.roots(c)
    real = tuple(sorted(float(r.real) for r in roots if abs(r.imag) < 1e-9))
    return (float(np.polyval(c, 0.0)), (float(xv), float(np.polyval(c, xv))), real)
