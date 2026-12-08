"""ข้อ 33 — L⁻¹{1/(s − 2)³} = x²e^{2x}/2: (n, a, k/n!) = (2, 2, 1/2) (the family of sut73112_math.q18; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut73112_math.q18 import TOL, check, solve  # noqa: F401

PARAMS = {"k": 1.0, "a": 2.0, "n": 2}
ANSWER = (2, 2.0, 0.5)
VARIANTS = [{"a": -1.0}, {"k": 2.0}, {"n": 1}]
