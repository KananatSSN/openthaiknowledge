"""ข้อ 34 — ∫(6x² + x − 1)/((x + 1)(x² + 1)) dx = 2 ln|x + 1| + 2 ln(x² + 1) − 3 arctan x + C: coefficients (2, 2, −3) (the family of sut72892_math.q34; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut72892_math.q34 import TOL, check, solve  # noqa: F401

PARAMS = {"num": (6.0, 1.0, -1.0), "r": -1.0, "beta": 0.0, "gamma": 1.0}
ANSWER = (2.0, 2.0, -3.0)
VARIANTS = [{"num": (1.0, 0.0, 1.0)}, {"r": 2.0}, {"num": (2.0, 3.0, 4.0), "beta": 4.0, "gamma": 5.0}]
