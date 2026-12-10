"""ข้อ 15 — as MathForTU 2565 ข้อ 19, solved there: legs L with AB + CD = 2L, height (12/13)L, so (12/13)L² = 624, L = 26 and
CD = 26 − 10 = 16."""

from otk.sheets.tu8548_math.q19 import check, solve  # noqa: F401

PARAMS = {'area': 624, 'cos': (5, 13)}
ANSWER = 16
VARIANTS = [{'area': 156}, {'area': 2496}, {'area': 2400, 'cos': (28, 100)}]
