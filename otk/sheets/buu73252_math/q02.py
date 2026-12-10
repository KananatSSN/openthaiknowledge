"""ข้อ 2 — y⁴ + (y‴)^{3/2} = cos x: ODE of order 3; clearing the fractional power ((y‴)³ = (cos x − y⁴)²) gives
ระดับขั้น 3. The answer is (kind, order, degree) (``_class``).
"""

from ._class import describe, describe_numeric

PARAMS = {"terms": ((1.0, (((0,), 4),)), (1.0, (((3,), 1.5),)), (-1.0, ()))}
ANSWER = ("ODE", 3, 3)
VARIANTS = [{"terms": ((1.0, (((0,), 4),)), (1.0, (((3,), 2),)), (-1.0, ()))}, {"terms": ((1.0, (((1,), 1),)), (1.0, (((2,), 2.5),)))}, {"terms": ((1.0, (((4,), 1),)), (1.0, (((1,), 0.5),)))}]


def solve(terms):
    return describe(terms)[:3]


def check(terms):
    return describe_numeric(terms)[:3]
