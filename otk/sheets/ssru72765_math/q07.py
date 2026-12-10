"""ข้อ 5 — f = 2 on (0, 1) and 1 on [1, 2): integrable on [0, 2] with ∫ f = 2 + 1 = 3 (ssru72762 ข้อ 5 with the value at 1 equal to 1)."""

from otk.sheets.ssru72762_math.q07 import TOL, check, solve  # noqa: F401

PARAMS = {"v": (2.0, 1.0, 1.0)}
ANSWER = 3.0
VARIANTS = [{"v": (0.0, 5.0, -1.0)}, {"v": (2.0, 2.0, 7.0)}, {"v": (-1.0, 4.0, 4.0)}]
NOTE = "A 'show that' item with a graph to draw; recorded as the value of the integral. v = (value on (0, 1), on (1, 2), at 1)."
