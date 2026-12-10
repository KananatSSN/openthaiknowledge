"""ข้อ 1.7 — y′ + y tan x = eˣ: μ = e^{∫tan x dx} = e^{ln sec x} = sec x.

The answer is μ at x = 0.5, 1 (normalized μ(0) = 1). ``check`` integrates tan x by Gauss quadrature and exponentiates.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"k": 1.0}
XS = (0.5, 1.0)
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 0.5}]
TOL = 1e-10


def solve(k=1.0):
    """For y′ + k y tan x the factor is sec^k x."""
    return tuple(1 / math.cos(x) ** k for x in XS)


def check(k=1.0):
    return tuple(math.exp(gauss(lambda t: k * math.tan(t), 0.0, x)) for x in XS)


ANSWER = solve()
