"""ข้อ 20 — (1, √3, 2) in spherical coordinates: ρ = √8, θ = π/3, φ = arccos(2/√8) = π/4 (buu73233 ข้อ 19)."""

import math

from otk.sheets.buu73233_math.q19 import TOL, check, solve  # noqa: F401

PARAMS = {"p": (1.0, math.sqrt(3), 2.0)}
ANSWER = (math.sqrt(8), math.pi / 3, math.pi / 4)
VARIANTS = [{"p": (1.0, 1.0, 1.0)}, {"p": (-2.0, 0.5, -1.0)}, {"p": (0.0, 3.0, 4.0)}]
