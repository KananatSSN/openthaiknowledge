"""ข้อ 25 — as the 2 ธ.ค. 66 paper (31202), solved there: the tank holds 4116 L; going from 4/7 to 1/3 uses 980 L."""

from otk.sheets.samsen31202_math.q25 import check, solve  # noqa: F401

PARAMS = {'w': 140, 'ln': 140, 'h': 210, 'f1': (4, 7), 'f2': (1, 3)}
ANSWER = 980
VARIANTS = [{'f2': (1, 7)}, {'h': 300}, {'w': 100, 'f1': (2, 3)}]
