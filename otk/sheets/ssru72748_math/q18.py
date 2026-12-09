"""ข้อ 13.3 — S = {aE₂₂ : a ∈ R} (only the middle entry) in M₃(R): E₁₂·E₂₂ = E₁₂ ∉ S: not a left ideal.

The answer is the verdict. ``solve`` decides from the zero pattern, ``check`` multiplies random matrices (ssru72746 ``_mask``).
"""

from otk.sheets.ssru72746_math._mask import VARIANTS, by_pattern, by_sampling  # noqa: F401

MID = ((0, 0, 0), (0, 1, 0), (0, 0, 0))
PARAMS = {"mask": MID}
ANSWER = "not a left ideal"


def solve(mask=MID):
    return "left ideal" if by_pattern(mask, "left") else "not a left ideal"


def check(mask=MID):
    return "left ideal" if by_sampling(mask, "left") else "not a left ideal"
