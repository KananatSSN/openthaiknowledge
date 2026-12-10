"""ข้อ 6 — lim_{x→∞} (2x^{4/3} − π²)/(−7x + (22/7)²x^{1/3}): the numerator grows like 2x^{4/3}, the denominator like −7x, so the
ratio behaves like −(2/7)x^{1/3} → −∞. The answer is "-inf".

``check`` evaluates at x = 10⁹ and 10¹² and sees large negative values growing like x^{1/3}.
"""

import math

PARAMS = {"a": 2.0, "b": -7.0}
ANSWER = "-inf"
VARIANTS = [{"a": -2.0}, {"b": 7.0}, {"a": 1.0, "b": -1.0}]


def solve(a=2.0, b=-7.0):
    return "-inf" if a / b < 0 else "inf"


def check(a=2.0, b=-7.0):
    def f(x):
        return (a * x ** (4 / 3) - math.pi ** 2) / (b * x + (22 / 7) ** 2 * x ** (1 / 3))

    v1, v2 = f(1e9), f(1e12)
    if abs(v2 / v1 - 10) < 0.01:       # grows like x^{1/3}: ×10 for ×1000 in x
        return "-inf" if v2 < 0 else "inf"
    return None
