"""ข้อ 16 — as the 2 ธ.ค. 66 paper (31202), solved there: each skirt sells for 360 with cost : profit = 5 : 1, so 60 profit each and 240 in all."""

from otk.sheets.samsen31202_math.q16 import check, solve  # noqa: F401

PARAMS = {'n': 4, 'total': 1440, 'r': (5, 1)}
ANSWER = 240
VARIANTS = [{'total': 1680}, {'r': (3, 1)}, {'n': 3, 'total': 1620}]
