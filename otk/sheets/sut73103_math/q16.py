"""ข้อ 16 — สมการใดไม่ใช่สมการแม่นตรง: options 3 and 5 both fail.

(x² + 2xy) dx − x² dy: M_y = 2x, N_x = −2x. xy′ = y + 2xeˣ, i.e. (y + 2xeˣ) dx − x dy:
M_y = 1, N_x = −1. The printed key leaves this item blank; as printed it has two correct
options. The answer is (3, 5). Closed test: symbolic M_y − N_x on the terms; numeric:
finite differences.
"""

from . import _eqs
from ._pick import lacking

PARAMS = {"options": (1, 2, 3, 4, 5)}
ANSWER = (3, 5)
VARIANTS = [{"options": (1, 2, 4, 6)}, {"options": (3, 6, 7)}, {"options": (2, 5)}]
NOTE = "As printed, options 3 and 5 are both not exact; the answer key leaves the item blank."


def solve(options=(1, 2, 3, 4, 5)):
    return lacking(_eqs.Q16, options, "exact")


def check(options=(1, 2, 3, 4, 5)):
    return lacking(_eqs.Q16, options, "exact", numeric=True)
