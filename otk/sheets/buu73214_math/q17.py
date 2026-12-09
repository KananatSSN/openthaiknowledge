"""ข้อ 17 — 2y″ + y′ + y = e^y: อันดับ 2, ระดับขั้น 1 (e^y involves y only, not a derivative). The answer is
(order, degree) (buu73252 ``_class``, e^y as an "exp" factor).
"""

from otk.sheets.buu73252_math._class import describe, describe_numeric

PARAMS = {"terms": ((2.0, (((2,), 1),)), (1.0, (((1,), 1),)), (1.0, (((0,), 1),)), (-1.0, (((0,), "exp"),)))}
ANSWER = (2, 1)
VARIANTS = [{"terms": ((2.0, (((2,), 3),)), (-1.0, (((0,), "exp"),)))}, {"terms": ((1.0, (((1,), 1),)), (-1.0, (((0,), "exp"),)))}, {"terms": ((1.0, (((3,), 2),)), (1.0, (((1,), 1),)))}]


def solve(terms):
    return describe(terms)[1:3]


def check(terms):
    return describe_numeric(terms)[1:3]
