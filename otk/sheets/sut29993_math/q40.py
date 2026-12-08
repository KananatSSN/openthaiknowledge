"""ข้อ 40 — cond(A) ของ A = [[1, c], [c, 1]] (c ≠ ±1) ในนอร์มยูนิฟอร์ม.

‖A‖∞ = 1 + |c| and A⁻¹ = [[1, −c], [−c, 1]]/(1 − c²), so cond∞(A) = (1 + |c|)²/|1 − c²| = (1 + |c|)/|1 − |c||,
which grows without bound as |c| → 1: A is ill-conditioned for c near ±1. The answer is the value at
c = 0.5: 3. ``check`` uses ``numpy.linalg.cond`` with the ∞-norm.
"""

import numpy as np

PARAMS = {"c": 0.5}
ANSWER = 3.0
VARIANTS = [{"c": 0.9}, {"c": -0.99}, {"c": 3.0}]
TOL = 1e-9
NOTE = ("The key gives no answer; cond∞(A) = (1 + |c|)/|1 − |c||, large for c near ±1. "
        "The item is recorded at c = 0.5, where cond∞(A) = 3.")


def solve(c=0.5):
    return (1 + abs(c)) / abs(1 - abs(c))


def check(c=0.5):
    return float(np.linalg.cond(np.array([[1.0, c], [c, 1.0]]), np.inf))
