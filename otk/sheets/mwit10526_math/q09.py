"""ข้อ 9 — as in the 8352 recollection of the same paper: p ◆ q with p = x + y, q = y − x is x² + y² = (p² + q²)/2: 17 ◆ 31 = (289 + 961)/2 = 625, √625 = 25."""

from otk.sheets.mwit8352_math.q09 import check, solve  # noqa: F401

PARAMS = {'p': 17, 'q': 31}
ANSWER = 25.0
VARIANTS = [{'p': 7, 'q': 1}, {'p': 10, 'q': 10}, {'p': 3, 'q': 4}]
TOL = 1e-12
