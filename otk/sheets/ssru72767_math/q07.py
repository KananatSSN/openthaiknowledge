"""ข้อ 5 — f = 2 on (0, 1) ∪ (1, 2) and 1 at x = 1: integrable on [0, 2] with ∫ f = 4 (ssru72762 ข้อ 5)."""

from otk.sheets.ssru72762_math.q07 import TOL, check, solve  # noqa: F401

PARAMS = {"v": (2.0, 2.0, 1.0)}
ANSWER = 4.0
VARIANTS = [{"v": (0.0, 5.0, -1.0)}, {"v": (2.0, 1.0, 7.0)}, {"v": (-1.0, 4.0, 4.0)}]
NOTE = "A 'show that' item; recorded as the value of the integral. v = (value on (0, 1), on (1, 2), at 1)."
