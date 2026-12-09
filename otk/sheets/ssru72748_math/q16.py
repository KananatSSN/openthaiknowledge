"""ข้อ 13.1 — S = {aE₂₂ : a ∈ R} (only the middle entry) in M₃(R): aE₂₂·bE₂₂ = abE₂₂: a subring.

The answer is the verdict. ``solve`` decides from the zero pattern, ``check`` multiplies random matrices (ssru72746 ``_mask``).
"""

from otk.sheets.ssru72746_math._mask import VARIANTS, by_pattern, by_sampling  # noqa: F401

MID = ((0, 0, 0), (0, 1, 0), (0, 0, 0))
PARAMS = {"mask": MID}
ANSWER = "subring"


def solve(mask=MID):
    return "subring" if by_pattern(mask, "subring") else "not a subring"


def check(mask=MID):
    return "subring" if by_sampling(mask, "subring") else "not a subring"
