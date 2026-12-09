"""ข้อ 1 — ∂u/∂x + ∂u/∂y = x² + y²: two independent variables, so PDE; the highest derivative is first order and
appears to the first power: อันดับ 1, ระดับขั้น 1. The answer is (kind, order, degree) (``_class``).
"""

from ._class import describe, describe_numeric

PARAMS = {"terms": ((1.0, (((1, 0), 1),)), (1.0, (((0, 1), 1),)), (-1.0, ()))}
ANSWER = ("PDE", 1, 1)
VARIANTS = [{"terms": ((1.0, (((2, 0), 1),)), (1.0, (((0, 1), 1),)), (-1.0, ()))}, {"terms": ((1.0, (((1, 0), 1),)), (-1.0, ()))}, {"terms": ((1.0, (((1, 1), 2),)), (1.0, (((0, 0), 1),)))}]


def solve(terms):
    return describe(terms)[:3]


def check(terms):
    return describe_numeric(terms)[:3]
