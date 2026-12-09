"""ข้อ 11 — lim_{x→−2⁻}(x − b)/(x² + 5x + 6) (b = 5): the denominator (x + 2)(x + 3) → 0⁻ from the left (x + 2 < 0, x + 3 > 0)
and the numerator → −2 − b < 0, so +∞.

The answer is "inf". ``check`` evaluates just left of −2 (``_lim``).
"""

from ._lim import blowup

PARAMS = {"b": 5.0}
ANSWER = "inf"
VARIANTS = [{"b": -5.0}, {"b": 0.0}, {"b": -1.0}]


def solve(b=5.0):
    return "inf" if -2 - b < 0 else "-inf"


def check(b=5.0):
    return blowup(lambda x: (x - b) / (x * x + 5 * x + 6), -2.0, -1)
