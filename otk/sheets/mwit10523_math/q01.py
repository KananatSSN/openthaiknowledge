"""ข้อ 1 — as in the 8519 recollection of the same paper: a = 8q + 3 and 3a = 26q + 1 with the same quotient q: 24q + 9 = 26q + 1, q = 4, a = 35 (option 3)."""

from otk.sheets.mwit8519_math.q01 import check, solve  # noqa: F401

PARAMS = {'d1': 8, 'r1': 3, 'm': 3, 'd2': 26, 'r2': 1}
ANSWER = 35
VARIANTS = [{'d2': 25, 'r2': 2}, {'r1': 1, 'd2': 22, 'r2': 5}, {'m': 2, 'd2': 17, 'r2': 3}]
NOTE = "The middle of the stem is not remembered; read with the recollector's added condition that the two quotients are equal."
