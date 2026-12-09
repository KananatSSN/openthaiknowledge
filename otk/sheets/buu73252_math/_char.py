"""General solution of a constant-coefficient equation from its characteristic polynomial (coefficients high to low).

``basis`` strips the zero roots, then solves the remaining quadratic, or biquadratic a r⁴ + b r² + c, by formula;
``basis_numeric`` clusters numpy's roots, the cluster size being the multiplicity. Both return the
basis in the form of buu73248 q11: sorted (power of x, α, β, "exp"/"cos"/"sin").
"""

import cmath

import numpy as np

from otk.sheets.buu73248_math.q11 import _basis


def _key(z):
    return (round(z.real, 9) + 0.0, round(abs(z.imag), 9) + 0.0)


def basis(coeffs):
    coeffs = list(coeffs)
    zeros = 0
    while coeffs and coeffs[-1] == 0:
        coeffs.pop()
        zeros += 1
    roots = [0j] * zeros
    if len(coeffs) == 3:
        a, b, c = coeffs
        d = cmath.sqrt(b * b - 4 * a * c)
        roots += [(-b + d) / (2 * a), (-b - d) / (2 * a)]
    elif len(coeffs) == 5 and coeffs[1] == coeffs[3] == 0:
        a, _, b, _, c = coeffs
        d = cmath.sqrt(b * b - 4 * a * c)
        for w in ((-b + d) / (2 * a), (-b - d) / (2 * a)):
            roots += [cmath.sqrt(w), -cmath.sqrt(w)]
    else:
        raise ValueError("only zero roots times a quadratic or biquadratic")
    mult = {}
    for z in roots:
        if z.imag >= -1e-12:
            mult[_key(z)] = mult.get(_key(z), 0) + 1
    return _basis(mult)


def basis_numeric(coeffs):
    """numpy's roots, grouped into clusters within 1e-4: a cluster's size is the multiplicity, its mean the root."""
    clusters = []
    for z in np.roots(np.array(coeffs, float)):
        z = complex(z)
        for group in clusters:
            if abs(group[0] - z) < 1e-4:
                group.append(z)
                break
        else:
            clusters.append([z])
    mult = {}
    for group in clusters:
        z = sum(group) / len(group)
        if z.imag >= -1e-9:
            mult[_key(z)] = len(group)
    return _basis(mult)
