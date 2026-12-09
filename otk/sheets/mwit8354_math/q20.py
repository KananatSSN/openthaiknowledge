"""ข้อ 21 — as 8519 item 16: 90 women reading 7 books and 60 men reading 2, a mean of 5."""

from otk.sheets.mwit8519_math.q16 import check, solve  # noqa: F401

PARAMS = {"n": 150, "pct": 60, "w": 7, "m": 2}
ANSWER = 5.0
VARIANTS = [{"pct": 30}, {"w": 10, "m": 4}, {"n": 50, "pct": 50}]
TOL = 1e-12
