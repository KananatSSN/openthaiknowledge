"""ข้อ 13 — as the 2 ธ.ค. 66 paper (31202), solved there (its item 12): y = 45, x = 180 − 55 = 125 and z = 135 − 55 = 80, so x − y + 2z = 240."""

from otk.sheets.samsen31202_math.q12 import check, solve  # noqa: F401

PARAMS = {'adh': 135.0, 'efg': 55.0}
ANSWER = 240.0
VARIANTS = [{'adh': 120.0}, {'efg': 70.0}, {'adh': 130.0, 'efg': 60.0}]
TOL = 1e-6
