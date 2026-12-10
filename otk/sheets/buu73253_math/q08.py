"""ข้อ 8 — L⁻¹{4/s⁴ + 2/s − 1/(s + 2)²} = (2/3)t³ + 2 − te^{−2t} (the family of buu73254 q10: a = 4, b = 2, c = 1, r = −2)."""

import math

from otk.sheets.buu73254_math.q10 import T, TOL, check, solve  # noqa: F401

PARAMS = {"a": 4.0, "b": 2.0, "c": 1.0, "r": -2.0}
ANSWER = tuple(2 / 3 * t ** 3 + 2 - t * math.exp(-2 * t) for t in T)
VARIANTS = [{"a": 6.0}, {"r": 1.0}, {"c": -3.0, "b": 0.0}]
