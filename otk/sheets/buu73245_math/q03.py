"""ข้อ 3 — characteristic roots 1, 1, 3 ± 2i: y = (c₁ + c₂x)eˣ + e^{3x}(c₃cos 2x + c₄sin 2x) (buu73239 ``_roots``)."""

from otk.sheets.buu73239_math._roots import from_poly, from_roots, poly_from_roots

PARAMS = {"roots": ((1.0, 0.0), (1.0, 0.0), (3.0, -2.0), (3.0, 2.0))}
ANSWER = ((0.0, 1.0, 0.0), (0.0, 3.0, 2.0), (1.0, 1.0, 0.0))
VARIANTS = [{"roots": ((0.0, 0.0), (0.0, 0.0), (0.0, 0.0), (2.0, 0.0))}, {"roots": ((0.0, 1.0), (0.0, -1.0), (0.0, 1.0), (0.0, -1.0))},
            {"roots": ((-1.0, 0.0), (2.0, 0.0), (1.0, 3.0), (1.0, -3.0))}]
TOL = 1e-5


def solve(roots=PARAMS["roots"]):
    return from_roots(roots)


def check(roots=PARAMS["roots"]):
    return from_poly(poly_from_roots(roots))
