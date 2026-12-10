"""ข้อ 17 — Z₂₃ × Z₆₆ ≅ Z₁₅₁₈ (gcd 1), 1518 = 2·3·11·23: τ = 16 subgroups (ssru72745 ข้อ 6)."""

from otk.sheets.ssru72745_math.q06 import check, solve  # noqa: F401

PARAMS = {"m": 23, "n": 66}
ANSWER = 16
VARIANTS = [{"m": 4, "n": 9}, {"m": 8, "n": 3}, {"m": 5, "n": 7}]
