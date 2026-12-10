"""ข้อ 1 — as the 2 ธ.ค. 66 paper (31202), solved there: from 60 to 360, 61 multiples of 5, 26 of 12 and 6 of 60: 81."""

from otk.sheets.samsen31202_math.q01 import check, solve  # noqa: F401

PARAMS = {'lo': 60, 'hi': 360, 'a': 5, 'b': 12}
ANSWER = 81
VARIANTS = [{'hi': 500}, {'b': 8}, {'lo': 1, 'hi': 100, 'a': 3, 'b': 7}]
