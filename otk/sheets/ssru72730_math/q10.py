"""ข้อ 1.10 — the angle between 2x + y + z = 2562 and x + 2y − z = 2019: cos = |3|/(√6·√6) = 1/2, π/3 (buu73233 ข้อ 3)."""

import math

from otk.sheets.buu73233_math.q03 import TOL, check, solve  # noqa: F401

PARAMS = {"n1": (2.0, 1.0, 1.0), "n2": (1.0, 2.0, -1.0)}
ANSWER = math.pi / 3
VARIANTS = [{"n1": (1.0, 0.0, 0.0)}, {"n2": (1.0, 1.0, 1.0)}, {"n1": (2.0, -1.0, 3.0), "n2": (0.0, 4.0, 1.0)}]
