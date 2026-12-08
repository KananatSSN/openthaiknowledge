"""ข้อ 27 — x²y″ + xy′ − y = 3√x with y_p = u/x + v x: here u multiplies 1/x, so u′ = −(k/2)x^p and u = −k x^{p+1}/(2(p + 1)) = −x^{3/2}; answer (coefficient, power) = (−1, 3/2) (the family of sut73110_math.q24; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut73110_math.q24 import TOL, check, solve  # noqa: F401

PARAMS = {"k": 3.0, "p": 0.5}
ANSWER = (-1.0, 1.5)
VARIANTS = [{"k": 6.0}, {"p": 1.5}, {"k": 2.0, "p": 3.0}]
