"""The equations of ข้อ 15 (digest 15–18) in buu73252 ``_class`` monomial form, with their side conditions as (point, order).

``kind`` gives (ODE/PDE, order, degree) and ``nature`` (linear?, homogeneous?, IVP/BVP) from the terms (buu73252 ``describe``);
a forcing term is written with no factors and its value at a sample point. ``kind_numeric`` measures the order from the slots
the residual depends on and the degree by a log-slope on the top-order slots; ``nature_numeric`` uses buu73252
``describe_numeric`` for linearity and the residual at y ≡ 0 for homogeneity.
"""

import math

from otk.sheets.buu73252_math._class import describe, describe_numeric, residual

EQS = {
    "15": ([(1.0, (((3,), 2),)), (-1.0, (((0,), 4),))], ()),
    "16": ([(1.0, (((0, 1), 4),)), (-1.0, (((3, 0), 1),))], ()),
    "17": ([(1.0, (((3,), 1),)), (3.0, (((1,), 1),)), (0.5, (((0,), 1),)), (-0.23, ())], ((0.0, 0), (0.0, 1), (0.0, 2), (0.0, 3))),
    "18": ([(1.0, (((2,), 1),)), (-4.0, (((0,), 1),))], ((0.0, 0), (4.0, 1))),
    "e1": ([(1.0, (((2,), 1),)), (1.0, (((0,), 2),)), (-1.0, ())], ((1.0, 0), (1.0, 1))),
    "e2": ([(1.0, (((0, 2), 1),)), (-1.0, (((2, 0), 1),))], ((0.0, 0), (1.0, 0))),
}


def _problem(points):
    if not points:
        return "none"
    return "IVP" if max(points) - min(points) < 1e-12 else "BVP"


def kind(eq):
    return describe(EQS[eq][0])[:3]


def kind_numeric(eq):
    terms = EQS[eq][0]
    slots = sorted({key for c, factors in terms if c for key, _ in factors})
    base = {key: 1.3 for key in slots}
    live = [key for key in slots if abs(residual(terms, {**base, key: 1.5}) - residual(terms, base)) > 1e-9]
    variables = {i for key in live for i, n in enumerate(key) if n and sum(key) > 0}
    order = max(sum(key) for key in live)

    def power(key):
        others = {k: 1.0 for k in slots}
        r0 = residual(terms, {**others, key: 0.0})
        r1 = residual(terms, {**others, key: 1.7}) - r0
        r2 = residual(terms, {**others, key: 3.4}) - r0
        return round(math.log(r2 / r1) / math.log(2.0))

    degree = max(power(key) for key in live if sum(key) == order)
    return ("PDE" if len(variables) > 1 else "ODE", order, degree)


def nature(eq):
    terms, conds = EQS[eq]
    homogeneous = all(factors for c, factors in terms if c)
    return (describe(terms)[3], homogeneous, _problem([p for p, _ in conds]))


def nature_numeric(eq):
    terms, conds = EQS[eq]
    keys = {key for c, factors in terms for key, _ in factors}
    homogeneous = abs(residual(terms, {key: 0.0 for key in keys})) < 1e-12
    return (describe_numeric(terms)[3], homogeneous, _problem(sorted(p for p, _ in conds)))
