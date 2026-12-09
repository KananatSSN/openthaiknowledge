"""ข้อ 9 — as 8519 item 15: one rare box in 12, buying 2, probability 1/6."""

from otk.sheets.mwit8519_math.q15 import check, solve  # noqa: F401

PARAMS = {"N": 12, "k": 2}
ANSWER = 1 / 6
VARIANTS = [{"k": 1}, {"N": 20, "k": 5}, {"N": 6, "k": 3}]
TOL = 1e-12
