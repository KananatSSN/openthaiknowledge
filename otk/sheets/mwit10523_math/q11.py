"""ข้อ 11 — as in the 8519 recollection of the same paper: 0.123456789101112… (the counting numbers written out): 9 one-digit and 180 two-digit places, so place 2024 is digit
(2024 − 189 − 1) mod 3 = 1 of 100 + 611 = 711, i.e. 1."""

from otk.sheets.mwit8519_math.q11 import check, solve  # noqa: F401

PARAMS = {'n': 2024}
ANSWER = 1
VARIANTS = [{'n': 10}, {'n': 15}, {'n': 100000}]
