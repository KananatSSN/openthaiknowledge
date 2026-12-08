"""ข้อ 10 — ∫₀^{π/4}∫_{tan x}^{1} 1/(1 + y²) dy dx = (arctan 1)²/2 = π²/32 (the family of sut73103_math.q02; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut73103_math.q02 import check, solve  # noqa: F401

PARAMS = {"c": 1.0}
ANSWER = math.pi ** 2 / 32
VARIANTS = [{"c": math.sqrt(3)}, {"c": 2.0}, {"c": 0.5}]
