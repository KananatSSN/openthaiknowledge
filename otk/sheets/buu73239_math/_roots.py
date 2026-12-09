"""The basis of a constant-coefficient homogeneous ODE from its characteristic roots: each root a ± bi of multiplicity m gives
x^k e^{ax}cos bx and x^k e^{ax}sin bx for k < m. The answer lists (k, a, b) with b ≥ 0, sorted.

``from_roots`` counts the given roots; ``from_poly`` expands the polynomial (numpy), finds its roots again with ``np.roots``
and clusters them (multiple roots come back spread by ~1e−5), so the multiplicities are measured, not read off.
"""

from collections import Counter

import numpy as np


def _terms(counted):
    out = []
    for (a, b), m in counted.items():
        if b < 0:
            continue
        out += [(float(k), a, b) for k in range(m)]
    return tuple(sorted(out))


def from_roots(roots):
    return _terms(Counter((float(a), float(b)) for a, b in roots))


def from_poly(coeffs):
    found = np.roots(coeffs)
    clusters = []
    for r in found:
        for c in clusters:
            if abs(np.mean(c) - r) < 1e-3:
                c.append(r)
                break
        else:
            clusters.append([r])
    counted = Counter()
    for c in clusters:
        z = np.mean(c)
        counted[(round(float(z.real), 6) + 0.0, round(float(z.imag), 6) + 0.0)] += len(c)
    return _terms(counted)


def poly_from_roots(roots):
    return np.real(np.poly([complex(a, b) for a, b in roots]))
