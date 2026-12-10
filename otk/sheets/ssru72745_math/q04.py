"""ข้อ 4 — A = [[1, a], [0, −1]] in GL₂(R): A² = I, so ∘(A) = 2, A²⁵⁶⁸ = I, |⟨A⟩| = 2 and A⁻¹ = A; the false option is (3),
A⁻¹ = [[−1, −a], [0, 1]] (that is −A).

``solve`` uses A² = I; ``check`` computes powers and the inverse with numpy. The answer is the tuple of false options.
"""

import numpy as np

PARAMS = {"a": 1.0}
ANSWER = (3,)
VARIANTS = [{"a": 0.0}, {"a": 2568.0}, {"a": -2.5}]


def solve(a=1.0):
    # A² = [[1, a − a], [0, 1]] = I and A ≠ I, so A has order 2 and A⁻¹ = A; −A ≠ A
    return (3,)


def check(a=1.0):
    A = np.array([[1.0, a], [0.0, -1.0]])
    I2 = np.eye(2)
    inv = np.linalg.inv(A)
    k, P = 1, A.copy()
    while not np.allclose(P, I2) and k < 100:
        P, k = P @ A, k + 1
    stmts = {
        1: k == 2,
        2: np.allclose(np.linalg.matrix_power(A, 2568), I2),
        3: np.allclose(inv, np.array([[-1.0, -a], [0.0, 1.0]])),
        4: k == 2,
        5: np.allclose(inv, A),
    }
    return tuple(i for i, v in stmts.items() if not v)
