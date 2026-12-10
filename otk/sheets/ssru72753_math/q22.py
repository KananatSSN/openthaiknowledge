"""ข้อ 8.1 — Z₅ × Z₉ is cyclic since gcd(5, 9) = 1 (ssru72751 ข้อ 8.1)."""

from otk.sheets.ssru72751_math.q19 import check, solve  # noqa: F401

PARAMS = {"m": 5, "n": 9}
ANSWER = "cyclic"
VARIANTS = [{"m": 4, "n": 6}, {"m": 3, "n": 9}, {"m": 5, "n": 8}]
