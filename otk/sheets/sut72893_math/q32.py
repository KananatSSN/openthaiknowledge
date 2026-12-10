"""ข้อ 32 — a_4 ของ sin(2x) (ข้อ 31's family)."""

import math  # noqa: F401

from .q31 import TOL, check, solve  # noqa: F401

PARAMS = {"k": 2.0, "n": 4}
ANSWER = 0.0
VARIANTS = [{"n": 3}, {"k": 3.0}, {"k": -1.0, "n": 5}]
