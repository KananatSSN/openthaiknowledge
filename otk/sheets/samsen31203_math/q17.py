"""ข้อ 17 — as the 2 ธ.ค. 66 paper (31202), solved there: cost 20000, sale 23800: profit 3800, 19% (option 4)."""

from otk.sheets.samsen31202_math.q17 import check, solve  # noqa: F401

PARAMS = {'tag': 28000, 'markup': 40, 'off': 15, 'opts': ((3200, 14), (3200, 15), (3800, 17), (3800, 19))}
ANSWER = 4
VARIANTS = [{'off': 10, 'opts': ((3200, 14), (5200, 26), (3800, 17), (3800, 19))}, {'markup': 75, 'opts': ((3200, 14), (3200, 15), (7800, 48.75), (3800, 19))}, {'tag': 35000, 'opts': ((3200, 14), (4750, 19), (3800, 17), (3800, 20))}]
