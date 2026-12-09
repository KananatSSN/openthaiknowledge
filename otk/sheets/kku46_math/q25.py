"""ข้อ 25 — ordered (a, b, c) from 1-6 with sum 11: C(10, 2) − 3·C(4, 2) = 45 − 18 = 27.

The answer is the count. The kku23631_math solver with total 11."""

from otk.sheets.kku23631_math.q26 import check, solve  # noqa: F401

PARAMS = {'faces': 6, 'total': 11}
ANSWER = 27
VARIANTS = [{'total': 10}, {'total': 7}, {'faces': 4, 'total': 8}]
