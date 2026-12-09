"""ข้อ 13 — lim_{x→∞}(7x⁵ + a x⁸ + 4x + 1)/(x⁷ + 2x − 7) (a = −11): degree 8 over degree 7 with leading ratio a < 0, so −∞.

The answer is "-inf". ``check`` evaluates at x = 10⁴, 10⁸ (``_lim``).
"""

from ._lim import at_infinity

PARAMS = {"a": -11.0}
ANSWER = "-inf"
VARIANTS = [{"a": 3.0}, {"a": -1.0}, {"a": 0.5}]


def solve(a=-11.0):
    return "-inf" if a < 0 else "inf"


def check(a=-11.0):
    return at_infinity(lambda x: (7 * x ** 5 + a * x ** 8 + 4 * x + 1) / (x ** 7 + 2 * x - 7), 1)
