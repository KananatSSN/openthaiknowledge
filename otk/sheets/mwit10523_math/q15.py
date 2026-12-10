"""ข้อ 15 — as in the 8519 recollection of the same paper: one secret box among 12, a customer buys 2: P(secret) = 2/12 = 1/6."""

from otk.sheets.mwit8519_math.q15 import check, solve  # noqa: F401

PARAMS = {'N': 12, 'k': 2}
ANSWER = 0.16666666666666666
VARIANTS = [{'k': 1}, {'N': 20, 'k': 5}, {'N': 6, 'k': 3}]
TOL = 1e-12
