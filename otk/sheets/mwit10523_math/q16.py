"""ข้อ 16 — as in the 8519 recollection of the same paper: 150 members, 60% women reading 7 books a month and men 2: (90·7 + 60·2)/150 = 5 books."""

from otk.sheets.mwit8519_math.q16 import check, solve  # noqa: F401

PARAMS = {'n': 150, 'pct': 60, 'w': 7, 'm': 2}
ANSWER = 5.0
VARIANTS = [{'pct': 30}, {'w': 10, 'm': 4}, {'n': 50, 'pct': 50}]
TOL = 1e-12
