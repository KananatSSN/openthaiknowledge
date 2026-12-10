"""ข้อ 14.2 — I = the matrices with only a middle column: M·(ve₂ᵀ) = (Mv)e₂ᵀ ∈ I: a left ideal.

The answer is the verdict. ``solve`` uses the zero pattern; ``check`` multiplies random matrices (ssru72746 ``_mask``).
"""

from otk.sheets.ssru72746_math._mask import VARIANTS, by_pattern, by_sampling  # noqa: F401

COL = ((0, 1, 0), (0, 1, 0), (0, 1, 0))
PARAMS = {"mask": COL}
ANSWER = "left ideal"


def solve(mask=COL):
    return "left ideal" if all(by_pattern(mask, k) for k in ('left',)) else "not a left ideal"


def check(mask=COL):
    return "left ideal" if all(by_sampling(mask, k) for k in ('left',)) else "not a left ideal"
