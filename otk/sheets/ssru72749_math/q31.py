"""ข้อ 25.3 — the subgroup lattice of Z₁₉*: covers 1–2, 1–3, 2–6, 3–6, 3–9, 6–18, 9–18 (by order) (ssru72747 ข้อ 16.3)."""

from otk.sheets.ssru72747_math.q24 import NOTE, check, solve  # noqa: F401

PARAMS = {"n": 19}
ANSWER = ((1, 2), (1, 3), (2, 6), (3, 6), (3, 9), (6, 18), (9, 18))
VARIANTS = [{"n": 10}, {"n": 14}, {"n": 22}]
