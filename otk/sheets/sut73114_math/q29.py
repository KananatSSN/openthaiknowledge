"""ข้อ 29 — y_p = k x^p/(p² − 1) = −4√x; answer −4 (the family of sut73110_math.q25; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut73110_math.q25 import TOL, check, solve  # noqa: F401

PARAMS = {"k": 3.0, "p": 0.5}
ANSWER = -4.0
VARIANTS = [{"k": 6.0}, {"p": 1.5}, {"k": 2.0, "p": 3.0}]
