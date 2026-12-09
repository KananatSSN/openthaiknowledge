"""ข้อ 13.3 — S = the diagonal matrices in M₃(R): M·D is not diagonal in general: not a left ideal.

The answer is the verdict. ``solve`` decides from the zero pattern (``_mask``); ``check`` multiplies random matrices with numpy.
"""

from ._mask import DIAG, VARIANTS, by_pattern, by_sampling  # noqa: F401

PARAMS = {"mask": DIAG}
ANSWER = "not a left ideal"


def solve(mask=DIAG):
    return "left ideal" if by_pattern(mask, "left") else "not a left ideal"


def check(mask=DIAG):
    return "left ideal" if by_sampling(mask, "left") else "not a left ideal"
