"""ข้อ 1 — มุมระหว่างระนาบ x + y = 1 และ 2x + y − 2z = 2: normals (1, 1, 0), (2, 1, −2): cos = 3/(√2·3) = 1/√2, θ = π/4 (buu73233 ข้อ 3)."""

import math

from otk.sheets.buu73233_math.q03 import TOL, check, solve  # noqa: F401

PARAMS = {"n1": (1.0, 1.0, 0.0), "n2": (2.0, 1.0, -2.0)}
ANSWER = math.pi / 4
VARIANTS = [{"n1": (1.0, 0.0, 0.0)}, {"n2": (1.0, 1.0, 1.0)}, {"n1": (2.0, -1.0, 3.0), "n2": (0.0, 4.0, 1.0)}]
