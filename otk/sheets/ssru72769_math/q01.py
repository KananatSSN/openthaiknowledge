"""ข้อ 1 — f(x) = x/(x² + 1) is continuous at x = 1: lim f = f(1) = 1/2 (ssru72761 ข้อ 8)."""

from otk.sheets.ssru72761_math.q08 import TOL, check, solve  # noqa: F401

PARAMS = {"num": (1, 0), "den": (1, 0, 1), "x0": 1}
ANSWER = 0.5
VARIANTS = [{"x0": 0}, {"x0": -3}, {"num": (1, 1, 1), "x0": 2}]
NOTE = "A proof by ε–δ; recorded as the limit at x₀, which equals f(x₀)."
