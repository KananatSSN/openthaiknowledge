"""ข้อ 13.1 — S = the diagonal matrices in M₃(R): the product of diagonal matrices is diagonal: a subring.

The answer is the verdict. ``solve`` decides from the zero pattern (``_mask``); ``check`` multiplies random matrices with numpy.
"""

from ._mask import DIAG, VARIANTS, by_pattern, by_sampling  # noqa: F401

PARAMS = {"mask": DIAG}
ANSWER = "subring"


def solve(mask=DIAG):
    return "subring" if by_pattern(mask, "subring") else "not a subring"


def check(mask=DIAG):
    return "subring" if by_sampling(mask, "subring") else "not a subring"
