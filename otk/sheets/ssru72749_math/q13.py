"""ข้อ 13 — 23⁻¹ in Z₆₆*: 23² = 529 = 8·66 + 1, so 23⁻¹ = 23 (ssru72745 ข้อ 14.2)."""

from otk.sheets.ssru72745_math.q19 import check, solve  # noqa: F401

PARAMS = {"a": 23, "n": 66}
ANSWER = 23
VARIANTS = [{"a": 7}, {"a": 5}, {"a": 13, "n": 20}]
