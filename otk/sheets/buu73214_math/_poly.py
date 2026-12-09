"""f(x) = 3x⁴ − 8x³ + 6 of ข้อ 1–3 as (a, b, c) in a x⁴ + b x³ + c, with exact and numeric helpers.

Critical points: f′ = x²(4a x + 3b), so x = 0 and x = −3b/(4a). ``critical_numeric`` takes numpy's roots of the derivative
polynomial instead.
"""

import numpy as np


def f(a, b, c, x):
    return a * x ** 4 + b * x ** 3 + c


def critical(a, b):
    return tuple(sorted({0.0, -3 * b / (4 * a)}))


def critical_numeric(a, b, c):
    roots = np.roots(np.polyder(np.array([a, b, 0.0, 0.0, c])))
    return tuple(sorted({round(float(z.real), 6) + 0.0 for z in roots if abs(z.imag) < 1e-6}))


def slope(a, b, c, x, h=1e-6):
    return (f(a, b, c, x + h) - f(a, b, c, x - h)) / (2 * h)
