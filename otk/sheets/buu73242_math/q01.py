"""ข้อ 1 — characteristic roots 0, 7, −7, −7, ±i/2: y = c₁ + c₂e^{7x} + (c₃ + c₄x)e^{−7x} + c₅cos(x/2) + c₆sin(x/2).

The answer is the basis as (power of x, a, b) for x^k e^{ax}(cos bx, sin bx) (buu73239 ``_roots``); ``check`` recovers the roots
from the expanded polynomial.
"""

from otk.sheets.buu73239_math._roots import from_poly, from_roots, poly_from_roots

PARAMS = {"roots": ((0.0, 0.0), (7.0, 0.0), (-7.0, 0.0), (-7.0, 0.0), (0.0, 0.5), (0.0, -0.5))}
ANSWER = ((0.0, -7.0, 0.0), (0.0, 0.0, 0.0), (0.0, 0.0, 0.5), (0.0, 7.0, 0.0), (1.0, -7.0, 0.0))
VARIANTS = [{"roots": ((1.0, 0.0), (1.0, 0.0), (1.0, 0.0), (2.0, 0.0), (0.0, 1.0), (0.0, -1.0))},
            {"roots": ((0.0, 0.0), (0.0, 0.0), (-1.0, 2.0), (-1.0, -2.0), (3.0, 0.0), (-3.0, 0.0))},
            {"roots": ((2.0, 1.0), (2.0, -1.0), (2.0, 1.0), (2.0, -1.0), (5.0, 0.0), (-4.0, 0.0))}]
TOL = 1e-5


def solve(roots=PARAMS["roots"]):
    return from_roots(roots)


def check(roots=PARAMS["roots"]):
    return from_poly(poly_from_roots(roots))
