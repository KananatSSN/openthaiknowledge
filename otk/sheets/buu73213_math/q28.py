"""ข้อ 28 — y″ − 5(y′)² − y (= 0): อันดับ 2, ระดับขั้น 1.

The answer is (order, degree) (buu73252 ``_class``).
"""

from otk.sheets.buu73252_math._class import describe, describe_numeric

PARAMS = {"terms": ((1.0, (((2,), 1),)), (-5.0, (((1,), 2),)), (-1.0, (((0,), 1),)))}
ANSWER = (2, 1)
VARIANTS = [{"terms": ((1.0, (((2,), 3),)), (-5.0, (((1,), 2),)))}, {"terms": ((1.0, (((1,), 2),)), (-1.0, (((0,), 1),)))}, {"terms": ((1.0, (((3,), 1),)), (-5.0, (((2,), 4),)))}]


def solve(terms):
    return describe(terms)[1:3]


def check(terms):
    return describe_numeric(terms)[1:3]
