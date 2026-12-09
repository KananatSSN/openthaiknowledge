"""ข้อ 17.1 — 2 is not prime in Z[√−5]: 2 | 6 = (1 + √−5)(1 − √−5) but divides neither factor (ssru72746 ข้อ 17.1 with q = 2)."""

from otk.sheets.ssru72746_math.q24 import NOTE, check, solve  # noqa: F401

PARAMS = {"q": 2, "d": 5}
ANSWER = "not prime"
VARIANTS = [{"q": 3}, {"q": 7}, {"q": 11}]
