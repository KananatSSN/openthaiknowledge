"""ข้อ 2 — z = 1728, y = ∛z = 12, x = √y = 2√3: √3·x + 2y = 6 + 24 = 30.

The answer is the value. ``solve`` simplifies exactly where it can; ``check`` evaluates in floating point.
"""

import math

PARAMS = {"z": 1728}
ANSWER = 30.0
VARIANTS = [{"z": 27}, {"z": 8}, {"z": 216}]
TOL = 1e-9


def solve(z=1728):
    y = round(z ** (1 / 3))
    if y ** 3 != z:
        y = z ** (1 / 3)
    return math.sqrt(3 * y) + 2 * y


def check(z=1728):
    y = math.exp(math.log(z) / 3)
    return math.sqrt(3) * math.sqrt(y) + 2 * y
