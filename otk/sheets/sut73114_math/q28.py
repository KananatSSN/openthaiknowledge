"""ข้อ 28 — v (multiplying x): v′ = (k/2)x^{p−2}, v = k x^{p−1}/(2(p − 1)) = −3/√x; answer (−3, −1/2) (the family of sut73110_math.q23; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut73110_math.q23 import TOL, check, solve  # noqa: F401

PARAMS = {"k": 3.0, "p": 0.5}
ANSWER = (-3.0, -0.5)
VARIANTS = [{"k": 6.0}, {"p": 1.5}, {"k": 2.0, "p": 3.0}]
