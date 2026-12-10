"""ข้อ 11 — as the 2 ธ.ค. 66 paper (31202), solved there: 56° + 34° = 90°, so A is a right angle and xy = AD·BC = 70 (the printed AD does not fit the angles)."""

from otk.sheets.samsen31202_math.q11 import check, solve  # noqa: F401

PARAMS = {'ad': 5, 'bc': 14, 'b': 56.0, 'c': 34.0}
ANSWER = 70
VARIANTS = [{'bc': 10, 'ad': 5}, {'ad': 3}, {'b': 45.0, 'c': 45.0, 'ad': 6, 'bc': 12}]
