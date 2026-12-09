"""ข้อ 9 — lim (x → 1⁺) x/(1 − x²) = −∞ (numerator → 1, denominator → 0⁻) (ssru72761 ข้อ 9)."""

from otk.sheets.ssru72761_math.q09 import TOL, check, solve  # noqa: F401

PARAMS = {"num": (1, 0), "den": (-1, 0, 1), "x0": 1, "side": 1}
ANSWER = "-inf"
VARIANTS = [{"side": -1}, {"x0": -1}, {"x0": 0}]
NOTE = "A proof by definition; recorded as the limit."
