"""ข้อ 21 — for x > 1, |1 + x − 2x²| = (2x + 1)(x − 1), and √(x + 3) − 2 ≈ (x − 1)/4: 3·4 = 12.

``side`` is +1 for x → 1⁺ (−1 for 1⁻) and the 3 under the root is ``c`` with 2 = √(1 + c). ``check`` goes near 1."""
import math

PARAMS = {'side': 1, 'c': 3}
ANSWER = 12
TOL = 1e-3
VARIANTS = [{'side': -1}, {'c': 8}, {'c': 0, 'side': -1}]


def solve(side, c):
    return side * 3 * 2 * math.sqrt(1 + c)


def check(side, c):
    x = 1 + side * 1e-5
    return abs(1 + x - 2 * x * x) / (math.sqrt(x + c) - math.sqrt(1 + c))
