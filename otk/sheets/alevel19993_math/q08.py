"""ข้อ 8 — With t = 2^(1/4) the product is (1 + t² + t³)(1 + t² − t³) = (1 + t²)² − t⁶ = 1 + 2t² + t⁴ − t⁶ = 3.

``base`` is the 2 of the paper; then the value is 1 + base + (2 − base)√base.
``check`` evaluates the powers."""
import math

PARAMS = {'base': 2}
ANSWER = 3
VARIANTS = [{'base': 3}, {'base': 4}, {'base': 9}]


def solve(base=2):
    return 1 + base + (2 - base) * math.sqrt(base)


def check(base=2):
    return base ** 0.25 * (1 + base ** 0.5 + base ** 0.75) * (base ** -0.25 + base ** 0.25 - base ** 0.5)
