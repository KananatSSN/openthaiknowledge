"""ข้อ 19 — as the 2 ธ.ค. 66 paper (31202), solved there: the cat gains 15 m an hour, so 1 m takes 4 minutes: 15.02 (option 1)."""

from otk.sheets.samsen31202_math.q19 import check, solve  # noqa: F401

PARAMS = {'mouse': 120, 'cat': 135, 'lead': 1, 'opts': (4, 8, 15, 17)}
ANSWER = 1
VARIANTS = [{'cat': 130, 'opts': (4, 6, 15, 17)}, {'lead': 2, 'opts': (4, 8, 15, 17)}, {'mouse': 115, 'opts': (4, 8, 15, 3)}]
