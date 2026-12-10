"""ข้อ 8 — lim (x → −1) x/(x + 2) = −1/1 = −1 (ssru72761 ข้อ 8)."""

from otk.sheets.ssru72761_math.q08 import TOL, check, solve  # noqa: F401

PARAMS = {"num": (1, 0), "den": (1, 2), "x0": -1}
ANSWER = -1.0
VARIANTS = [{"x0": 0}, {"x0": 3}, {"num": (1, 1, 1), "x0": 2}]
NOTE = "A proof by ε–δ; recorded as the limit."
