"""ข้อ 16 — (y″)⁵ − y²y′ + (y‴)² = 3: อันดับ 3, ระดับขั้น 2. The answer is (order, degree) (buu73252 ``_class``).
"""

from otk.sheets.buu73252_math._class import describe, describe_numeric

PARAMS = {"terms": ((1.0, (((2,), 5),)), (-1.0, (((0,), 2), ((1,), 1))), (1.0, (((3,), 2),)), (-3.0, ()))}
ANSWER = (3, 2)
VARIANTS = [{"terms": ((1.0, (((2,), 5),)), (1.0, (((3,), 1),)))}, {"terms": ((1.0, (((2,), 5),)), (-3.0, ()))}, {"terms": ((1.0, (((1,), 2),)), (1.0, (((4,), 3),)))}]


def solve(terms):
    return describe(terms)[1:3]


def check(terms):
    return describe_numeric(terms)[1:3]
