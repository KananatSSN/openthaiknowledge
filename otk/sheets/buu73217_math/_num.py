"""Numeric derivatives and limits for the checks.

``deriv`` is a central difference with one Richardson step (h, h/2), error O(h⁴); ``deriv2`` the same for the second
derivative. ``near`` averages a function's values at a ± h (a removable point) and extrapolates in h.
"""


def deriv(f, x, h=1e-3):
    d1 = (f(x + h) - f(x - h)) / (2 * h)
    d2 = (f(x + h / 2) - f(x - h / 2)) / h
    return (4 * d2 - d1) / 3


def deriv2(f, x, h=1e-3):
    d1 = (f(x + h) - 2 * f(x) + f(x - h)) / (h * h)
    d2 = (f(x + h / 2) - 2 * f(x) + f(x - h / 2)) / (h * h / 4)
    return (4 * d2 - d1) / 3


def near(f, a, h=1e-4):
    g1 = (f(a + h) + f(a - h)) / 2
    g2 = (f(a + h / 2) + f(a - h / 2)) / 2
    return (4 * g2 - g1) / 3
