"""ข้อ 4.1 — I = {[[x, 0, y], [0, 0, 0], [z, 0, w]]}: the corner pattern is closed under products (a subring), but E₁₁·E₁₂ = E₁₂ leaves it: not an
ideal.

The answer is (subring verdict, ideal verdict). ``solve`` uses the zero pattern; ``check`` multiplies random matrices (ssru72746
``_mask``).
"""

from otk.sheets.ssru72746_math._mask import VARIANTS, by_pattern, by_sampling  # noqa: F401

CORNERS = ((1, 0, 1), (0, 0, 0), (1, 0, 1))
PARAMS = {"mask": CORNERS}
ANSWER = ("subring", "not an ideal")


def _verdict(test, mask):
    return ("subring" if test(mask, "subring") else "not a subring",
            "ideal" if test(mask, "left") and test(mask, "right") else "not an ideal")


def solve(mask=CORNERS):
    return _verdict(by_pattern, mask)


def check(mask=CORNERS):
    return _verdict(by_sampling, mask)
