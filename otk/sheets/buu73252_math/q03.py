"""ข้อ 3 — (d³y/dx³)⁴ + (d⁵y/dx⁵)³ = 2: ODE, อันดับ 5 (the highest derivative), ระดับขั้น 3 (its power).
The answer is (kind, order, degree) (``_class``).
"""

from ._class import describe, describe_numeric

PARAMS = {"terms": ((1.0, (((3,), 4),)), (1.0, (((5,), 3),)), (-2.0, ()))}
ANSWER = ("ODE", 5, 3)
VARIANTS = [{"terms": ((1.0, (((3,), 4),)), (1.0, (((5,), 1),)), (-2.0, ()))}, {"terms": ((1.0, (((6,), 2),)), (1.0, (((5,), 3),)))}, {"terms": ((1.0, (((3,), 4),)), (-2.0, ()))}]


def solve(terms):
    return describe(terms)[:3]


def check(terms):
    return describe_numeric(terms)[:3]
