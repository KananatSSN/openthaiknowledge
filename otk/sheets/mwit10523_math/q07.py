"""ข้อ 7 — as in the 8519 recollection of the same paper: 5 km a day for 3 days, then a rest day: in 4 weeks (28 days, 7 cycles) 7·15 = 105 km (option 2)."""

from otk.sheets.mwit8519_math.q07 import check, solve  # noqa: F401

PARAMS = {'km': 5, 'on': 3, 'off': 1, 'days': 28}
ANSWER = 105
VARIANTS = [{'days': 30}, {'on': 5, 'off': 2}, {'km': 3, 'days': 10}]
