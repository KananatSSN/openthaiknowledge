"""ข้อ 1 — characteristic roots 1, 1, 2, 3 ± 4i: y = (C₁ + C₂x)eˣ + C₃e²ˣ + e³ˣ(C₄cos 4x + C₅sin 4x).

The answer is the basis as (power of x, a, b) for x^k e^{ax}(cos bx, sin bx) (``_roots``). ``check`` rebuilds the characteristic
polynomial and recovers the roots and their multiplicities numerically.
"""

from ._roots import from_poly, from_roots, poly_from_roots

PARAMS = {"roots": ((1.0, 0.0), (1.0, 0.0), (2.0, 0.0), (3.0, 4.0), (3.0, -4.0))}
ANSWER = ((0.0, 1.0, 0.0), (0.0, 2.0, 0.0), (0.0, 3.0, 4.0), (1.0, 1.0, 0.0))
VARIANTS = [{"roots": ((0.0, 0.0), (0.0, 0.0), (0.0, 0.0), (-1.0, 0.0), (5.0, 0.0))},
            {"roots": ((0.0, 2.0), (0.0, -2.0), (0.0, 2.0), (0.0, -2.0), (1.0, 0.0))},
            {"roots": ((-2.0, 0.0), (1.0, 1.0), (1.0, -1.0), (4.0, 0.0), (4.0, 0.0))}]
TOL = 1e-5


def solve(roots=PARAMS["roots"]):
    return from_roots(roots)


def check(roots=PARAMS["roots"]):
    return from_poly(poly_from_roots(roots))
