"""ข้อ 6 — as in the 8352 recollection of the same paper: (1/2 − 1)(1/3 + 1)(1/4 − 1)…(1/2023 + 1), N = 2023 = 2m + 1: the factors pair to Π (2j − 1)(2j + 2)/((2j)(2j + 1)) =
(m + 1)/(2m + 1), with m minus signs: −1012/2023."""

from otk.sheets.mwit8352_math.q06 import check, solve  # noqa: F401

PARAMS = {'N': 2023}
ANSWER = -0.5002471576866041
VARIANTS = [{'N': 5}, {'N': 101}, {'N': 2025}]
TOL = 1e-15
