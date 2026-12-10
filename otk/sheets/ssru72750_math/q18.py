"""ข้อ 14.1 — I = the matrices with only a middle column: I·E₂₁ has a first column: not a right ideal.

The answer is the verdict. ``solve`` uses the zero pattern; ``check`` multiplies random matrices (ssru72746 ``_mask``).
"""

from otk.sheets.ssru72746_math._mask import VARIANTS, by_pattern, by_sampling  # noqa: F401

COL = ((0, 1, 0), (0, 1, 0), (0, 1, 0))
PARAMS = {"mask": COL}
ANSWER = "not a right ideal"


def solve(mask=COL):
    return "right ideal" if all(by_pattern(mask, k) for k in ('right',)) else "not a right ideal"


def check(mask=COL):
    return "right ideal" if all(by_sampling(mask, k) for k in ('right',)) else "not a right ideal"
