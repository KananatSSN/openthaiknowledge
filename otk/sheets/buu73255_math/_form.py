"""Form of y_p by undetermined coefficients: for each forcing piece xⁿe^{rx} (r complex for cos/sin) and characteristic
roots CHAR, y_p uses xˢ(A₀ + … + Aₙxⁿ)e^{rx} with s the multiplicity of r; the answer per piece is (s, s + n).

``solve`` counts r among the listed roots; ``check`` takes the multiplicity from numpy's polynomial and its derivatives.
"""

import numpy as np


def solve(char, pieces):
    out = []
    for n, r in pieces:
        s = sum(1 for c in char if abs(c - r) < 1e-12)
        out.append((s, s + n))
    return tuple(out)


def check(char, pieces):
    poly = np.poly(char)
    out = []
    for n, r in pieces:
        m, p = 0, poly
        while len(p) and abs(np.polyval(p, r)) < 1e-9:
            m += 1
            p = np.polyder(p)
        out.append((m, m + n))
    return tuple(out)
