"""ข้อ 6 — Z₉ × Z₁₂₁: 1089 − φ(9)φ(121) − 1 = 1089 − 660 − 1 = 428 zero divisors (ssru72746 ข้อ 9)."""

from otk.sheets.ssru72746_math.q09 import check, solve  # noqa: F401

PARAMS = {"m": 9, "n": 121}
ANSWER = 428
VARIANTS = [{"m": 4, "n": 9}, {"m": 2, "n": 3}, {"m": 6, "n": 4}]
