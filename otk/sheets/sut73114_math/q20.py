"""ข้อ 20 — y″ + 3y′ = x e^{3x}: 3 is not a root, y_p = (A + Bx)e^{3x} → powers (0, 1) (the family of sut73112_math.q09; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut73112_math.q09 import check, solve  # noqa: F401

PARAMS = {"p": 3.0, "q": 0.0, "r": 3.0, "n": 1}
ANSWER = (0, 1)
VARIANTS = [{"r": -3.0}, {"n": 2}, {"q": -18.0}]
