"""ข้อ 6 — lim_{x→c⁺} (x/c)^{1/sin(x − c)} (c = 2): ln of it is ln(x/c)/sin(x − c) → (1/x)/cos(x − c) → 1/c (L'Hôpital),
so the limit is e^{1/c} = √e.

The answer is e^{1/c}. ``check`` evaluates at x = c + h for h = 10⁻⁴ and 5·10⁻⁵ and extrapolates linearly to h = 0.
"""

import math

PARAMS = {"c": 2.0}
ANSWER = math.sqrt(math.e)
VARIANTS = [{"c": 1.0}, {"c": 4.0}, {"c": 0.5}]
TOL = 1e-7


def solve(c=2.0):
    return math.exp(1 / c)


def check(c=2.0):
    def g(h):
        return ((c + h) / c) ** (1 / math.sin(h))

    return 2 * g(5e-5) - g(1e-4)
