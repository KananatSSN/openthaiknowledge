"""ข้อ 3 — as the 2 ธ.ค. 66 paper (31202), solved there: 24 boys and 48 girls, so 6 groups of 4 boys and 8 girls (option 4)."""

from otk.sheets.samsen31202_math.q03 import check, solve  # noqa: F401

PARAMS = {'more': 24, 'grp': (3, 6), 'k': 6, 'opts': ((1, 3), (3, 5), (4, 6), (4, 8))}
ANSWER = 4
VARIANTS = [{'more': 12, 'opts': ((1, 3), (2, 4), (4, 6), (4, 8))}, {'k': 8, 'opts': ((1, 3), (3, 6), (4, 6), (4, 8))}, {'k': 12, 'opts': ((1, 3), (2, 4), (4, 6), (4, 8))}]
