"""ข้อ 8.3 — the subgroup lattice of Z₅ × Z₉ is the divisor lattice of 45: covers 1–3, 1–5, 3–9, 3–15, 5–15, 9–45, 15–45 (ssru72751 ข้อ 8.3)."""

from otk.sheets.ssru72751_math.q21 import NOTE, check, solve  # noqa: F401

PARAMS = {"m": 5, "n": 9}
ANSWER = ((1, 3), (1, 5), (3, 9), (3, 15), (5, 15), (9, 45), (15, 45))
VARIANTS = [{"m": 3, "n": 4}, {"m": 4, "n": 9}, {"m": 7, "n": 2}]
