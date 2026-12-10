"""ข้อ 7 — Z₂₄ × Z₆₇ is cyclic (gcd 1) of order 1608: φ(24)φ(67) = 8·66 = 528 generators (ssru72745 ข้อ 7)."""

from otk.sheets.ssru72745_math.q07 import check, solve  # noqa: F401

PARAMS = {"m": 24, "n": 67}
ANSWER = 528
VARIANTS = [{"m": 4, "n": 9}, {"m": 9, "n": 10}, {"m": 7, "n": 8}]
