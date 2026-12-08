"""ข้อ 14 — สมการใดไม่ใช่สมการเอกพันธุ์: option 1, xy′ − y = 1 (the constant breaks the scaling).

The answer is the tuple of options lacking the property among those offered: (1,).
``solve`` uses the shared closed classifier (equal total degree), ``check`` the numeric scaling test.
"""

from . import _eqs
from ._pick import lacking

PARAMS = {"options": (1, 2, 3, 4, 5)}
ANSWER = (1,)
VARIANTS = [{"options": (2, 3, 4, 5, 7)}, {"options": (1, 3, 6)}, {"options": (4, 5, 7)}]


def solve(options=(1, 2, 3, 4, 5)):
    return lacking(_eqs.Q14, options, "homogeneous")


def check(options=(1, 2, 3, 4, 5)):
    return lacking(_eqs.Q14, options, "homogeneous", numeric=True)
