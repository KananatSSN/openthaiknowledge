"""ข้อ 8 — lim (x → 2) 2x/(x − 3) = 4/(−1) = −4 (ssru72761 ข้อ 8)."""

from otk.sheets.ssru72761_math.q08 import TOL, check, solve  # noqa: F401

PARAMS = {"num": (2, 0), "den": (1, -3), "x0": 2}
ANSWER = -4.0
VARIANTS = [{"x0": 0}, {"x0": -3}, {"num": (1, 1, 1), "x0": 1}]
NOTE = "A proof by ε–δ; recorded as the limit."
