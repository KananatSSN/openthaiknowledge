"""ข้อ 20 — as the 2 ธ.ค. 66 paper (31202), solved there: 0.45 + 0.15 + 0.35 + 0.25 + 1.30 = 2.5 hours = 150 minutes (option 1)."""

from otk.sheets.samsen31202_math.q20 import check, solve  # noqa: F401

PARAMS = {'t': (45, 15, 35, 25, 130)}
ANSWER = 150
VARIANTS = [{'t': (45, 15, 35, 25, 100)}, {'t': (50, 50)}, {'t': (10, 20, 30)}]
