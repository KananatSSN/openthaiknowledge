"""ข้อ 24 — (x + 5)(x − 3) = 20 gives x² + 2x − 35 = 0, x = 5 (−7 is not a side).

The answer is x. The kku30593_math solver with these changes."""

from otk.sheets.kku30593_math.q17 import check, solve  # noqa: F401

PARAMS = {'less': 3, 'more': 5, 'area': 20}
ANSWER = 5
VARIANTS = [{'area': 9}, {'more': 7, 'area': 11}, {'less': 1, 'area': 40}]
