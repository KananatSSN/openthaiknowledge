"""ข้อ 7.2 — Z₂₇* is cyclic of order 18: the generators are 2, 5, 11, 14, 20, 23 (ssru72747 ข้อ 16.1)."""

from otk.sheets.ssru72747_math.q22 import check, solve  # noqa: F401

PARAMS = {"n": 27}
ANSWER = (2, 5, 11, 14, 20, 23)
VARIANTS = [{"n": 10}, {"n": 14}, {"n": 18}]
