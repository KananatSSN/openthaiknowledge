"""ข้อ 13.2 — S = the diagonal matrices in M₃(R): D·M is not diagonal in general: not a right ideal.

The answer is the verdict. ``solve`` decides from the zero pattern (``_mask``); ``check`` multiplies random matrices with numpy.
"""

from ._mask import DIAG, VARIANTS, by_pattern, by_sampling  # noqa: F401

PARAMS = {"mask": DIAG}
ANSWER = "not a right ideal"


def solve(mask=DIAG):
    return "right ideal" if by_pattern(mask, "right") else "not a right ideal"


def check(mask=DIAG):
    return "right ideal" if by_sampling(mask, "right") else "not a right ideal"
