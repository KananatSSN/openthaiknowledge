"""ข้อ 11 — lim (x → 2) (x² + 1)/(x − 1) = 5/1 = 5 (ssru72761 ข้อ 8)."""

from otk.sheets.ssru72761_math.q08 import TOL, check, solve  # noqa: F401

PARAMS = {"num": (1, 0, 1), "den": (1, -1), "x0": 2}
ANSWER = 5.0
VARIANTS = [{"x0": 0}, {"x0": -3}, {"num": (1, 1, 1), "x0": 4}]
NOTE = "A proof by ε–δ; recorded as the limit."
