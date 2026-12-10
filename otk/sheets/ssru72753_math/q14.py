"""ข้อ 3.2 — 61⁻¹ in Z₁₀₀*: 61·41 = 2501, so 41 (ssru72745 ข้อ 14.2)."""

from otk.sheets.ssru72745_math.q19 import check, solve  # noqa: F401

PARAMS = {"a": 61, "n": 100}
ANSWER = 41
VARIANTS = [{"a": 7}, {"a": 3, "n": 10}, {"a": 99}]
