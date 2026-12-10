"""ข้อ 26 — 3y‴ − 5y″ = e^y: อันดับ 3, ระดับขั้น 1.

The answer is (order, degree) (buu73252 ``_class``).
"""

from otk.sheets.buu73252_math._class import describe, describe_numeric

PARAMS = {"terms": ((3.0, (((3,), 1),)), (-5.0, (((2,), 1),)), (-1.0, (((0,), "exp"),)))}
ANSWER = (3, 1)
VARIANTS = [{"terms": ((3.0, (((4,), 1),)), (-1.0, (((0,), "exp"),)))}, {"terms": ((3.0, (((3,), 2),)), (-5.0, (((2,), 1),)))}, {"terms": ((1.0, (((1,), 1),)), (-1.0, (((0,), 1),)))}]


def solve(terms):
    return describe(terms)[1:3]


def check(terms):
    return describe_numeric(terms)[1:3]
