"""ข้อ 7.1 — Z₅₀* is cyclic of order 20; g generates iff g⁴ ≠ 1 and g¹⁰ ≠ 1: 3, 13, 17, 23, 27, 33, 37, 47 (ssru72747 ข้อ 16.1)."""

from otk.sheets.ssru72747_math.q22 import check, solve  # noqa: F401

PARAMS = {"n": 50}
ANSWER = (3, 13, 17, 23, 27, 33, 37, 47)
VARIANTS = [{"n": 10}, {"n": 14}, {"n": 18}]
