"""ข้อ 12 — lim_{x→0⁺} tan(√x)/(k√x) (k = 2): with u = √x → 0⁺, tan u/(k u) → 1/k = 1/2.

The answer is 1/k. ``check`` evaluates at x = 10⁻¹⁰.
"""

import math

PARAMS = {"k": 2.0}
ANSWER = 0.5
VARIANTS = [{"k": 1.0}, {"k": 5.0}, {"k": 0.5}]
TOL = 1e-8


def solve(k=2.0):
    return 1 / k


def check(k=2.0):
    x = 1e-10
    return math.tan(math.sqrt(x)) / (k * math.sqrt(x))
