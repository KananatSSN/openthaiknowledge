"""ข้อ 14.3 — I = the matrices with only a middle column: not a right ideal, so not a (two-sided) ideal.

The answer is the verdict. ``solve`` uses the zero pattern; ``check`` multiplies random matrices (ssru72746 ``_mask``).
"""

from otk.sheets.ssru72746_math._mask import VARIANTS, by_pattern, by_sampling  # noqa: F401

COL = ((0, 1, 0), (0, 1, 0), (0, 1, 0))
PARAMS = {"mask": COL}
ANSWER = "not an ideal"


def solve(mask=COL):
    return "ideal" if all(by_pattern(mask, k) for k in ('left', 'right')) else "not an ideal"


def check(mask=COL):
    return "ideal" if all(by_sampling(mask, k) for k in ('left', 'right')) else "not an ideal"
