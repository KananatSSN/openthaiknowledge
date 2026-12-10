"""ข้อ 25.1 — Z₁₉* is cyclic of order 18; g generates iff g⁶ ≠ 1 and g⁹ ≠ 1: 2, 3, 10, 13, 14, 15 (ssru72747 ข้อ 16.1)."""

from otk.sheets.ssru72747_math.q22 import check, solve  # noqa: F401

PARAMS = {"n": 19}
ANSWER = (2, 3, 10, 13, 14, 15)
VARIANTS = [{"n": 10}, {"n": 14}, {"n": 18}]
