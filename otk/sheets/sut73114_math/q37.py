"""ข้อ 37 — y″ − 2y′ + y = 4e^{3x}, y(0) = 3, y′(0) = 2: y = 2eˣ − 3x eˣ + e^{3x}; coefficients of (eˣ, x eˣ, e^{3x}) (the family of sut73112_math.q22; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut73112_math.q22 import TOL, check, solve  # noqa: F401

PARAMS = {"p": -2.0, "k": 4.0, "m": 3.0, "y0": 3.0, "v0": 2.0}
ANSWER = (2.0, -3.0, 1.0)
VARIANTS = [{"k": 8.0}, {"y0": 0.0}, {"m": 2.0, "v0": 0.0}]
