"""ข้อ 6 — lim_{x→−∞}(3 + √(x² + 12))/(2x + √(c²x² + 18)) (c = 3): for x < 0, √(x² + 12) ≈ −x and √(c²x² + 18) ≈ −c x, so the ratio
tends to (−1)/(2 − c) = 1.

The answer is 1/(c − 2). ``check`` evaluates at x = −10⁸.
"""

import math

PARAMS = {"c": 3.0}
ANSWER = 1.0
VARIANTS = [{"c": 4.0}, {"c": 1.0}, {"c": 0.5}]
TOL = 1e-6


def solve(c=3.0):
    return 1 / (c - 2)


def check(c=3.0):
    x = -1e8
    return (3 + math.sqrt(x * x + 12)) / (2 * x + math.sqrt(c * c * x * x + 18))
