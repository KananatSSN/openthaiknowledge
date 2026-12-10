"""ข้อ 10 — ∫₀^b (b − x)^{−1/2} dx (b = 4) = [−2√(b − x)]₀^b = 2√b = 4 (convergent improper integral).

The answer is 4. ``check`` sums Gauss quadrature over pieces shrinking geometrically toward x = b (in the distance b − x).
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"b": 4.0}
ANSWER = 4.0
VARIANTS = [{"b": 1.0}, {"b": 9.0}, {"b": 2.0}]
TOL = 1e-8


def solve(b=4.0):
    return 2 * math.sqrt(b)


def check(b=4.0):
    # in the distance d = b − x from the singular end, pieces [b·2^{−j−1}, b·2^{−j}]
    return sum(gauss(lambda d: 1 / math.sqrt(d), b * 2.0 ** (-j - 1), b * 2.0 ** -j) for j in range(1000))
