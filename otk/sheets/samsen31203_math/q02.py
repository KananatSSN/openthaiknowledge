"""ข้อ 2 — as the 2 ธ.ค. 66 paper (31202), solved there: spacing ห.ร.ม.(52, 72) = 4 m, 14 × 19 = 266 trees on the grid including the borders, 2394 baht."""

from otk.sheets.samsen31202_math.q02 import check, solve  # noqa: F401

PARAMS = {'w': 52, 'ln': 72, 'price': 9}
ANSWER = 2394
VARIANTS = [{'price': 12}, {'w': 60}, {'w': 36, 'ln': 84}]
