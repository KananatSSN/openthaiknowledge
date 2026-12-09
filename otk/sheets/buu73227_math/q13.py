"""ข้อ 13 — f = (x² − 4)/(2x − 4) (x < 2), √(3x² − 8) (2 ≤ x ≤ 4), (3x + 5)/x (x > 4): the left limit at 2 is (2 + 2)/2 = 2, the right
limit √(12 − 8) = 2, so lim_{x→2} f = 2.

The answer is 2. ``check`` evaluates the piecewise f on both sides of 2.
"""

import math

PARAMS = {"k": 3.0}
ANSWER = 2.0
VARIANTS = [{"k": 4.0}, {"k": 2.5}, {"k": 5.0}]
TOL = 1e-6


def solve(k=3.0):
    """With √(k x² − 4k + 4) for the middle piece (so it is 2 at x = 2), the limit stays 2."""
    return 2.0


def check(k=3.0):
    def f(x):
        if x < 2:
            return (x * x - 4) / (2 * x - 4)
        if x <= 4:
            return math.sqrt(k * x * x - 4 * k + 4)
        return (3 * x + 5) / x

    left, right = f(2 - 1e-9), f(2 + 1e-9)
    return (left + right) / 2 if abs(left - right) < 1e-6 else None
