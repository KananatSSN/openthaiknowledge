"""ข้อ 11 — รากของสมการลักษณะเฉพาะ 0, −1, 0, 2, 2 ± 4i, 3 ± 3i, 3 ± 3i: each root of multiplicity m gives
xᵏe^{αx}(cos βx, sin βx), k < m. y = C₁ + C₂x + C₃e^{−x} + C₄e^{2x} + e^{2x}(C₅cos 4x + C₆sin 4x)
+ e^{3x}((C₇ + C₈x)cos 3x + (C₉ + C₁₀x)sin 3x).

The answer is the sorted basis as (power of x, α, β, "cos"/"sin"/"exp"). ``solve`` counts multiplicities; ``check``
builds the polynomial with these roots and finds each root's multiplicity from numpy's polynomial derivatives.
"""

import numpy as np

PARAMS = {"roots": (0, -1, 0, 2, complex(2, 4), complex(3, 3), complex(3, 3))}
ANSWER = ((0, -1.0, 0.0, "exp"), (0, 0.0, 0.0, "exp"), (0, 2.0, 0.0, "exp"), (0, 2.0, 4.0, "cos"), (0, 2.0, 4.0, "sin"),
          (0, 3.0, 3.0, "cos"), (0, 3.0, 3.0, "sin"), (1, 0.0, 0.0, "exp"), (1, 3.0, 3.0, "cos"), (1, 3.0, 3.0, "sin"))
VARIANTS = [{"roots": (1, 1, 1)}, {"roots": (complex(0, 2), complex(0, 2), -1)}, {"roots": (0, 0, 0, complex(1, 1))}]


def _basis(mult):
    out = []
    for (a, b), m in mult.items():
        for k in range(m):
            out += [(k, a, b, "cos"), (k, a, b, "sin")] if b else [(k, a, 0.0, "exp")]
    return tuple(sorted(out))


def solve(roots=PARAMS["roots"]):
    mult = {}
    for r in roots:
        key = (float(complex(r).real), abs(float(complex(r).imag)))
        mult[key] = mult.get(key, 0) + 1
    # a conjugate pair is listed once (as a ± bi), so each listing counts once for the pair
    return _basis(mult)


def check(roots=PARAMS["roots"]):
    full = []
    for r in roots:
        r = complex(r)
        full += [r, r.conjugate()] if r.imag else [r]
    poly = np.poly(full)
    mult = {}
    for r in roots:
        r = complex(r)
        key = (float(r.real), abs(float(r.imag)))
        if key in mult:
            continue
        m, p = 0, poly
        while abs(np.polyval(p, r)) < 1e-6 * max(1.0, float(np.max(np.abs(p)))):
            m += 1
            p = np.polyder(p)
        mult[key] = m
    return _basis(mult)
