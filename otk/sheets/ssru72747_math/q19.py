"""ข้อ 14.2 — 17⁻¹ in Z₂₄*: 17² = 289 = 12·24 + 1, so 17⁻¹ = 17 (ssru72745 ข้อ 14.2)."""

from otk.sheets.ssru72745_math.q19 import check, solve  # noqa: F401

PARAMS = {"a": 17, "n": 24}
ANSWER = 17
VARIANTS = [{"a": 7}, {"a": 3, "n": 10}, {"a": 5, "n": 12}]
