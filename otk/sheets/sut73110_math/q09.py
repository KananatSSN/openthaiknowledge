"""ข้อ 9 — f(ρ, φ, θ) for the integrand 1/ρ: ρ sin φ, exponents of (ρ, sin φ) = (1, 1) (same family as sut73108_math ข้อ 03; its solve and check)."""

from otk.sheets.sut73108_math.q03 import check, solve  # noqa: F401
from otk.sheets.sut73108_math.q03 import TOL  # noqa: F401

PARAMS = {"m": -1}
ANSWER = (1, 1)
VARIANTS = [{"m": 0}, {"m": 1}, {"m": -2}]
