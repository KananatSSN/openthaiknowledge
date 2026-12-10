"""ข้อ 12 — L⁻¹{6/(s(s² + 4))} by convolution = (3/2)(1 − cos 2t) (the family of buu73254 q14: k = 6, w = 2)."""

import math

from otk.sheets.buu73254_math.q14 import T, TOL, check, solve  # noqa: F401

PARAMS = {"k": 6.0, "w": 2.0}
ANSWER = tuple(1.5 * (1 - math.cos(2 * t)) for t in T)
VARIANTS = [{"k": 1.0}, {"w": 1.0}, {"k": -2.0, "w": 0.5}]
