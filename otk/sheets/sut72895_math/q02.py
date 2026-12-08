"""ข้อ 2 — ∫ cos²(kx) dx (k = 1): (cos x sin x + x)/2, (sin 2x + 2x)/4 and x/2 + sin(2x)/4 are all x/2 + sin(2kx)/(4k) + c.

The answer is the tuple of true options: (1, 2, 3, 4) — "4" being "all of 1, 2 and 3". ``solve`` compares each with
x/2 + sin(2x)/4 up to a constant; ``check`` differentiates numerically. Option 3 is written for k = 1, so the variants with k ≠ 1 make it wrong.
"""

import math

from ._opts import by_constant, by_derivative, with_all

PARAMS = {"k": 1.0}
ANSWER = (1, 2, 3, 4)
VARIANTS = [{"k": 2.0}, {"k": 0.5}, {"k": 3.0}]
XS = (-1.0, 0.2, 0.9, 2.3)


def _options(k):
    """The printed forms, with x scaled to kx (and the 1/k the chain rule needs)."""
    return {1: lambda x: (math.cos(k * x) * math.sin(k * x) + k * x) / (2 * k),
            2: lambda x: (math.sin(2 * k * x) + 2 * k * x) / (4 * k),
            3: lambda x: x / 2 + math.sin(2 * k * x) / 4}


def solve(k=1.0):
    return with_all(by_constant(_options(k), lambda x: x / 2 + math.sin(2 * k * x) / (4 * k), XS))


def check(k=1.0):
    return with_all(by_derivative(_options(k), lambda x: math.cos(k * x) ** 2, XS))
