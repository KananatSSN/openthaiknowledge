"""ข้อ 28 — as the 2 ธ.ค. 66 paper (31202), solved there: the shaded cell runs 4, 12, 20 and the circle 3, 5, 7, so A = 28, B = 9 and A + B = 37."""

from otk.sheets.samsen31202_math.q28 import check, solve  # noqa: F401

PARAMS = {'sets': ((2, 4, 1, 3), (6, 12, 3, 5), (10, 20, 5, 7))}
ANSWER = 37
VARIANTS = [{'sets': ((2, 5, 1, 3), (6, 13, 3, 5), (10, 21, 5, 7))}, {'sets': ((2, 4, 1, 4), (6, 12, 3, 7), (10, 20, 5, 10))}, {'sets': ((1, 4, 1, 3), (5, 12, 3, 5), (9, 20, 5, 7))}]
