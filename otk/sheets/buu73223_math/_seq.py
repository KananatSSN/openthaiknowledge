"""Polynomial general terms of a sequence from its first terms.

``by_differences`` builds the Newton forward-difference table and converts it to coefficients of n², n, 1 (for terms up
to quadratic); ``by_fit`` least-squares fits a quadratic with numpy. A polynomial term of degree ≥ 1 is unbounded, so
the sequence diverges; a constant one converges.
"""

import numpy as np


def by_differences(terms):
    d1 = [b - a for a, b in zip(terms, terms[1:])]
    d2 = [b - a for a, b in zip(d1, d1[1:])]
    a2 = d2[0] / 2
    a1 = d1[0] - 3 * a2            # a(2) − a(1) = 3a2 + a1
    a0 = terms[0] - a2 - a1
    return (a2, a1, a0)


def by_fit(terms):
    ns = np.arange(1, len(terms) + 1)
    return tuple(float(c) for c in np.polyfit(ns, terms, 2))


def verdict(coeffs, tol=1e-9):
    return "diverges" if abs(coeffs[0]) > tol or abs(coeffs[1]) > tol else "converges"
