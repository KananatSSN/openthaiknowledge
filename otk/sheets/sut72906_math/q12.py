"""ข้อ 12 — รัศมีของ x² + y² + z² − 4√2x + 6√3y − √2z + 35 = 0: √(8 + 27 + 1/2 − 35) = √2/2 (the family of sut72901_math.q12; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut72901_math.q12 import TOL, check, solve  # noqa: F401

PARAMS = {"D": -4 * math.sqrt(2), "E": 6 * math.sqrt(3), "F": -math.sqrt(2), "G": 35.0}
ANSWER = math.sqrt(2) / 2
VARIANTS = [{"G": 30.0}, {"E": 2.0, "G": 5.0}, {"D": 0.0, "G": 20.0}]
