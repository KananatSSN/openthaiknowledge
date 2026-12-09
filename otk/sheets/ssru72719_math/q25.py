"""ข้อ 10.2 (digest 25) — ∫_{−∞}^{∞} x/(x⁴ + k)dx (k = 1): each half converges (∫₀^∞ = π/(4√k)), and the integrand is odd, so the
integral converges to 0.

The answer is ("converges", value). ``check`` integrates each half by Gauss quadrature over [0, 4¹²] in growing pieces (the tail
beyond is below 1/(2·4²⁴)) and adds them.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"k": 1.0}
ANSWER = ("converges", 0.0)
VARIANTS = [{"k": 4.0}, {"k": 0.25}, {"k": 9.0}]
TOL = 1e-9


def solve(k=1.0):
    half = math.pi / (4 * math.sqrt(k))
    return ("converges", half - half)


def check(k=1.0):
    edges = [0.0] + [4.0 ** i for i in range(-3, 13)]

    def half(sign):
        return sum(gauss(lambda x: sign * x / (x ** 4 + k), lo, hi) for lo, hi in zip(edges, edges[1:]))

    right = half(1)
    left = half(-1)                                       # ∫_{−∞}^0 x/(x⁴ + k)dx = −∫₀^∞
    if not math.isfinite(right):
        return "diverges"
    return ("converges", right + left)
