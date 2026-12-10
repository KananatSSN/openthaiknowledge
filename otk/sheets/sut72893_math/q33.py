"""ข้อ 33 — a_7 ของ sin(2x) (ข้อ 31's family)."""

import math  # noqa: F401

from .q31 import TOL, check, solve  # noqa: F401

PARAMS = {"k": 2.0, "n": 7}
ANSWER = -(2 ** 7) / math.factorial(7)
VARIANTS = [{"n": 3}, {"k": 3.0}, {"k": -1.0, "n": 5}]
