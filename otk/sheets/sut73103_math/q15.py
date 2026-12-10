"""ข้อ 15 — สมการใดไม่ใช่สมการเชิงเส้น: option 2, (x² − 2y) dx + xy dy = 0 (N depends on y).

The answer is the options lacking linearity: (2,). Closed test: N free of y and M affine in y;
numeric test: second differences of y′ in y.
"""

from . import _eqs
from ._pick import lacking

PARAMS = {"options": (1, 2, 3, 4, 5)}
ANSWER = (2,)
VARIANTS = [{"options": (1, 3, 4, 7)}, {"options": (2, 5, 6)}, {"options": (3, 4, 5)}]


def solve(options=(1, 2, 3, 4, 5)):
    return lacking(_eqs.Q15, options, "linear")


def check(options=(1, 2, 3, 4, 5)):
    return lacking(_eqs.Q15, options, "linear", numeric=True)
