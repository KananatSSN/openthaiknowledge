"""ข้อ 8 — lim (x → 1) (x + 1)/x = 2 (ssru72761 ข้อ 8)."""

from otk.sheets.ssru72761_math.q08 import TOL, check, solve  # noqa: F401

PARAMS = {"num": (1, 1), "den": (1, 0), "x0": 1}
ANSWER = 2.0
VARIANTS = [{"x0": 2}, {"x0": -3}, {"num": (1, 1, 1), "x0": 4}]
NOTE = "A proof by ε–δ; recorded as the limit."
