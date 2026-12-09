"""ข้อ 13.2 — S = {aE₂₂ : a ∈ R} (only the middle entry) in M₃(R): E₂₂·E₂₃ = E₂₃ ∉ S: not a right ideal.

The answer is the verdict. ``solve`` decides from the zero pattern, ``check`` multiplies random matrices (ssru72746 ``_mask``).
"""

from otk.sheets.ssru72746_math._mask import VARIANTS, by_pattern, by_sampling  # noqa: F401

MID = ((0, 0, 0), (0, 1, 0), (0, 0, 0))
PARAMS = {"mask": MID}
ANSWER = "not a right ideal"


def solve(mask=MID):
    return "right ideal" if by_pattern(mask, "right") else "not a right ideal"


def check(mask=MID):
    return "right ideal" if by_sampling(mask, "right") else "not a right ideal"
