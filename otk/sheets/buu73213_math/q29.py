"""ข้อ 29 — y (y″)² − t (y′)² = 0: อันดับ 2, ระดับขั้น 2.

The answer is (order, degree) (buu73252 ``_class``).
"""

from otk.sheets.buu73252_math._class import describe, describe_numeric

PARAMS = {"terms": ((1.0, (((0,), 1), ((2,), 2))), (-1.0, (((1,), 2),)))}
ANSWER = (2, 2)
VARIANTS = [{"terms": ((1.0, (((0,), 1), ((2,), 1))), (-1.0, (((1,), 2),)))}, {"terms": ((1.0, (((1,), 2),)),)}, {"terms": ((1.0, (((3,), 3),)), (-1.0, (((1,), 2),)))}]


def solve(terms):
    return describe(terms)[1:3]


def check(terms):
    return describe_numeric(terms)[1:3]
