"""ข้อ 10 — Ω = πR²/2 = 8π for R = 4 (same family as sut73108_math ข้อ 04; its solve and check)."""

import math

from otk.sheets.sut73108_math.q04 import check, solve  # noqa: F401
from otk.sheets.sut73108_math.q04 import TOL  # noqa: F401

PARAMS = {"R": 4.0}
ANSWER = 8 * math.pi
VARIANTS = [{"R": 1.0}, {"R": 2.0}, {"R": 3.0}]
