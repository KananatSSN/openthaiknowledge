"""ข้อ 25.2 — the six subgroups of the cyclic Z₁₉* (one per divisor of 18): {1}; {1, 18}; {1, 7, 11}; {1, 7, 8, 11, 12, 18};
{1, 4, 5, 6, 7, 9, 11, 16, 17}; Z₁₉* (ssru72747 ข้อ 16.2)."""

from otk.sheets.ssru72747_math.q23 import check, solve  # noqa: F401

PARAMS = {"n": 19}
ANSWER = ((1,), (1, 18), (1, 7, 11), (1, 7, 8, 11, 12, 18), (1, 4, 5, 6, 7, 9, 11, 16, 17), tuple(range(1, 19)))
VARIANTS = [{"n": 10}, {"n": 14}, {"n": 22}]
