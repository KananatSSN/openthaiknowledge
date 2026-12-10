"""ข้อ 11 — ∏(r + 1/r) = ∏(r² + 1)/∏r; ∏(r² + 1) = P(i)P(−i) = (−52)(−52) = 2704 and ∏r = −1, so the product is −2704.

The answer is the product for x⁶ − bx⁴ + bx² − 1. ``check`` takes the six roots with numpy."""

PARAMS = {'b': 25}
ANSWER = -2704
VARIANTS = [{'b': 10}, {'b': 40}, {'b': 6}]
TOL = 1e-6


def solve(b=25):
    Pi = -1 - b - b - 1          # i^6 - b i^4 + b i^2 - 1
    return -(Pi * Pi)


def check(b=25):
    import numpy as np
    r = np.roots([1, 0, -b, 0, b, 0, -1])
    assert all(abs(x.imag) < 1e-9 for x in r)
    v = float(np.prod([x.real + 1 / x.real for x in r]))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
