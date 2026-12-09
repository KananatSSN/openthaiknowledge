"""ข้อ 24.2 — A = I + cE₁₃ (c = 1) with E₁₃² = 0: Aᵏ = I + kcE₁₃ for every k ∈ Z, so ⟨A⟩ = {[[1, 0, k], [0, 1, 0], [0, 0, 1]] : k ∈ Z}.

The answer is the top-right entry of Aᵏ for k = −3, −1, 2, 7. ``check`` uses numpy matrix powers (of A⁻¹ for negative k).
"""

import numpy as np

PARAMS = {"c": 1.0}
KS = (-3, -1, 2, 7)
VARIANTS = [{"c": 2.0}, {"c": -0.5}, {"c": 3.0}]
TOL = 1e-12
NOTE = "The paper asks for a description of ⟨A⟩; recorded as the corner entry of Aᵏ at four exponents."


def solve(c=1.0):
    return tuple(k * c for k in KS)


def check(c=1.0):
    A = np.eye(3)
    A[0, 2] = c
    out = []
    for k in KS:
        M = np.linalg.matrix_power(A if k >= 0 else np.linalg.inv(A), abs(k))
        out.append(float(M[0, 2]))
    return tuple(out)


ANSWER = solve()
