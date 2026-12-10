"""ข้อ 17 — lim_{x→0⁺}(x + 1)^{k/x} (k = 1) = e^k = e (ln of it is k ln(1 + x)/x → k).

The answer is e^k. ``check`` evaluates at x = 10⁻⁵ and 2·10⁻⁵ and takes one Richardson step.
"""

import math

PARAMS = {"k": 1.0}
ANSWER = math.e
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 0.5}]
TOL = 1e-8


def solve(k=1.0):
    return math.exp(k)


def check(k=1.0):
    def f(x):
        return math.exp(k * math.log1p(x) / x)

    return 2 * f(1e-5) - f(2e-5)
