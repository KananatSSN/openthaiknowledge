"""ข้อ 10 — as the 2 ธ.ค. 66 paper (31202), solved there: stage 15 has 7/9 and 13/3 in places 7 and 13, adding to 46/9."""

from otk.sheets.samsen31202_math.q10 import check, solve  # noqa: F401

PARAMS = {'stage': 15, 'i': 7, 'j': 13}
ANSWER = 46 / 9
VARIANTS = [{'stage': 20}, {'i': 5}, {'stage': 12, 'i': 3, 'j': 9}]
TOL = 1e-12
