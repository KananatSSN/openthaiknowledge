"""ข้อ 27 — y t (y″)³ − t (y‴)² = 0: อันดับ 3, ระดับขั้น 2 (the power of y‴; the t factors do not matter).

The answer is (order, degree) (buu73252 ``_class``).
"""

from otk.sheets.buu73252_math._class import describe, describe_numeric

PARAMS = {"terms": ((1.0, (((0,), 1), ((2,), 3))), (-1.0, (((3,), 2),)))}
ANSWER = (3, 2)
VARIANTS = [{"terms": ((1.0, (((0,), 1), ((2,), 3))), (-1.0, (((3,), 1),)))}, {"terms": ((1.0, (((2,), 3),)),)}, {"terms": ((1.0, (((4,), 2),)), (-1.0, (((3,), 5),)))}]


def solve(terms):
    return describe(terms)[1:3]


def check(terms):
    return describe_numeric(terms)[1:3]
