"""ข้อ 5 — as the 2 ธ.ค. 66 paper (31202), solved there: eight churros weigh 1090.5 g, so the box is 9.5 g."""

from otk.sheets.samsen31202_math.q05 import check, solve  # noqa: F401

PARAMS = {'parts': ((28, 3, 16), (70, 7, 8), (7, 1, 4), (30, 0, 1)), 'n': 8, 'total': 1100}
ANSWER = 9.5
VARIANTS = [{'total': 1200}, {'n': 6, 'total': 830}, {'parts': ((28, 3, 16), (70, 7, 8), (7, 3, 4), (30, 0, 1))}]
TOL = 1e-9
