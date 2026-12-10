"""ข้อ 18 — as the 2 ธ.ค. 66 paper (31202), solved there: 60 bottles of 650 mL is 39 L, 70% milk: 27.3 L."""

from otk.sheets.samsen31202_math.q18 import check, solve  # noqa: F401

PARAMS = {'bottles': 60, 'ml': 650, 'milk': 70}
ANSWER = 27.3
VARIANTS = [{'milk': 50}, {'bottles': 100}, {'ml': 300, 'milk': 75}]
TOL = 1e-9
