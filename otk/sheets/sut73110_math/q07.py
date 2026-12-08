"""ข้อ 7 — ขอบเขตของ θ ของ ∫_{−4}^{4}∫₀^{√(16−x²)}∫₀^{√(16−x²−y²)} …: y ≥ 0 gives 0 ≤ θ ≤ π (same family as sut73108_math ข้อ 02; its solve and check)."""

import math  # noqa: F401
from otk.sheets.sut73108_math.q02 import check, solve  # noqa: F401


PARAMS = {"R": 4.0, "half": "y>=0"}
ANSWER = (0.0, math.pi)
VARIANTS = [{"R": 1.0}, {"half": "x<=0"}, {"half": "x>=0"}]
