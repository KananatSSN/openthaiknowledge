"""ข้อ 9 — L⁻¹{(s² + 2s + 9)/((s + 1)(s² + 1))} = 4e^{−t} − 3 cos t + 5 sin t (the family of buu73254 q11: num (1, 2, 9),
p = 1, w = 1)."""

import math

from otk.sheets.buu73254_math.q11 import T, TOL, check, solve  # noqa: F401

PARAMS = {"num": (1.0, 2.0, 9.0), "p": 1.0, "w": 1.0}
ANSWER = tuple(4 * math.exp(-t) - 3 * math.cos(t) + 5 * math.sin(t) for t in T)
VARIANTS = [{"num": (1.0, 0.0, 0.0)}, {"p": 3.0}, {"w": 2.0, "num": (0.0, 1.0, 4.0)}]
