"""ข้อ 11 — ∫₋∞^∞ x e^{−a x²} dx (a = 1): each half converges (∫₀^∞ = 1/(2a)) and the integrand is odd, so the value is 0.

The answer is (half integral, value) = (1/2, 0). ``check`` integrates by Gauss quadrature on [0, 12/√a] and [−12/√a, 12/√a].
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 1.0}
ANSWER = (0.5, 0.0)
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": 4.0}]
TOL = 1e-9


def solve(a=1.0):
    return (1 / (2 * a), 0.0)


def check(a=1.0):
    r = 12 / math.sqrt(a)
    half = gauss(lambda x: x * math.exp(-a * x * x), 0.0, r, 128)
    return (half, gauss(lambda x: x * math.exp(-a * x * x), -r, 0.0, 128) + half)
