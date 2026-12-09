"""ข้อ 17 (digest 21) — lim_{x→0⁺}(x + 1)^{1/x} = e (buu73234 ข้อ 17 with k = 1)."""

import math

from otk.sheets.buu73234_math.q17 import TOL, check, solve  # noqa: F401

PARAMS = {"k": 1.0}
ANSWER = math.e
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 0.5}]
