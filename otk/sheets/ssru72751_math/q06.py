"""ข้อ 2.4 (printed 2.2) — 71⁻¹ in Z₁₀₁*: 71·37 = 2627 = 26·101 + 1, so 37 (ssru72745 ข้อ 14.2)."""

from otk.sheets.ssru72745_math.q19 import check, solve  # noqa: F401

PARAMS = {"a": 71, "n": 101}
ANSWER = 37
VARIANTS = [{"a": 7}, {"a": 3, "n": 10}, {"a": 50}]
