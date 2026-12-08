"""ข้อ 23 — y″ − 2y′ − 2y = x e^{−√3x}: roots 1 ± √3, so −√3 is not one → (0, 1) (the family of sut73112_math.q09; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut73112_math.q09 import check, solve  # noqa: F401

PARAMS = {"p": -2.0, "q": -2.0, "r": -math.sqrt(3), "n": 1}
ANSWER = (0, 1)
VARIANTS = [{"r": 1 + math.sqrt(3)}, {"n": 2}, {"r": 1 - math.sqrt(3), "n": 0}]
