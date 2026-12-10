"""ข้อ 8 — lim_{x→∞}(e^{ax} + x)^{1/x} (a = 1): ln of it is ln(e^{ax} + x)/x = a + ln(1 + x e^{−ax})/x → a, so the limit is eᵃ = e.

The answer is eᵃ. ``check`` evaluates at x = 60/a.
"""

import math

PARAMS = {"a": 1.0}
ANSWER = math.e
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": 3.0}]
TOL = 1e-9


def solve(a=1.0):
    return math.exp(a)


def check(a=1.0):
    x = 60 / a
    return math.exp(math.log(math.exp(a * x) + x) / x)
