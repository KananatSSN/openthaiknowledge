"""ข้อ 9 — as the 2 ธ.ค. 66 paper (31202), solved there: each term is twice the last plus 3: 109, 221, 445, then 893; 221 − 109 + 445 = 557."""

from otk.sheets.samsen31202_math.q09 import check, solve  # noqa: F401

PARAMS = {'first': 4, 'm': 2, 'c': 3}
ANSWER = 557
VARIANTS = [{'first': 3}, {'c': 1}, {'m': 3, 'first': 2}]
