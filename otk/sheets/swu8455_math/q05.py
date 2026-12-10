"""ข้อ 5 — the same question as the Big Brain set bound in 8367, solved there: 1/4 − 1/100 = 6/25 (option 1)."""

from otk.sheets.swu8367_math.q16 import check, solve  # noqa: F401

PARAMS = {'lo': 4, 'hi': 99}
ANSWER = 6 / 25
VARIANTS = [{'lo': 2}, {'hi': 49}, {'lo': 10, 'hi': 19}]
TOL = 1e-12
