"""ข้อ 13.2 — S = {[[x, y, z], [0, a, 0], [0, b, 0]]}: in a product, rows 2 and 3 are multiples of the second row of the right factor, which is
(0, a′, 0): the pattern is closed, so S is a subring.

The answer is the verdict. ``solve`` uses the zero pattern; ``check`` multiplies random matrices (ssru72746 ``_mask``).
"""

from otk.sheets.ssru72746_math._mask import by_pattern, by_sampling

MASK = ((1, 1, 1), (0, 1, 0), (0, 1, 0))
PARAMS = {"mask": MASK}
ANSWER = "subring"
VARIANTS = [{"mask": ((1, 1, 1), (0, 1, 1), (0, 1, 0))}, {"mask": ((1, 0, 0), (0, 1, 0), (0, 0, 1))},
            {"mask": ((0, 1, 0), (0, 1, 0), (0, 1, 0))}]


def solve(mask=MASK):
    return "subring" if by_pattern(mask, "subring") else "not a subring"


def check(mask=MASK):
    return "subring" if by_sampling(mask, "subring") else "not a subring"
