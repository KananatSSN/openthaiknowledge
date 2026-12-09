"""ข้อ 15 — d³y/dx³ + 5(dy/dx)⁴ + y = 0: อันดับ 3, ระดับขั้น 1 (the power of y‴). The answer is (order, degree)
(buu73252 ``_class``).
"""

from otk.sheets.buu73252_math._class import describe, describe_numeric

PARAMS = {"terms": ((1.0, (((3,), 1),)), (5.0, (((1,), 4),)), (1.0, (((0,), 1),)))}
ANSWER = (3, 1)
VARIANTS = [{"terms": ((1.0, (((3,), 2),)), (5.0, (((1,), 4),)))}, {"terms": ((1.0, (((2,), 1),)), (5.0, (((1,), 4),)))}, {"terms": ((1.0, (((4,), 3),)),)}]


def solve(terms):
    return describe(terms)[1:3]


def check(terms):
    return describe_numeric(terms)[1:3]
