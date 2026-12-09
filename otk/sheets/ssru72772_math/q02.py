"""ข้อ 2 — (xy + zw)² ≤ (x² + z²)(y² + w²): the difference is (xw − yz)² ≥ 0 (Cauchy–Schwarz in R²).

A "show that" item; the answer records the least value of the difference over the exact grid −N…N (step 1/2): 0. ``solve`` uses the
identity; ``check`` evaluates the difference directly.
"""

from fractions import Fraction
from itertools import product

PARAMS = {"N": 2}
ANSWER = 0.0
VARIANTS = [{"N": 1}, {"N": 3}, {"N": 0}]
NOTE = "A 'show that' item; recorded as the least gap between the two sides (0, so the inequality holds and is sharp)."


def _grid(N):
    return [Fraction(i, 2) for i in range(-2 * N, 2 * N + 1)]


def solve(N=2):
    return float(min((x * w - y * z) ** 2 for x, y, z, w in product(_grid(N), repeat=4)))


def check(N=2):
    return float(min((x * x + z * z) * (y * y + w * w) - (x * y + z * w) ** 2 for x, y, z, w in product(_grid(N), repeat=4)))
