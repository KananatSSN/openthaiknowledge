"""ข้อ 27 — as the 2 ธ.ค. 66 paper (31202), solved there: the phone is 2/7 of 7/9, i.e. 2/9 of her money: 94500 at first, and 5% is 4725."""

from otk.sheets.samsen31202_math.q27 import check, solve  # noqa: F401

PARAMS = {'f1': (2, 9), 'f2': (2, 7), 'phone': 21000, 'pct': 5}
ANSWER = 4725
VARIANTS = [{'pct': 10}, {'phone': 18000}, {'f1': (1, 4)}]
