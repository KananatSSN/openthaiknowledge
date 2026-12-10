"""ข้อ 11.1 — φ(x) = b^x·I (b = 2) on (Z, +): φ(x + y) = b^{x+y}I = φ(x)φ(y), and b^x ≠ 0 so φ(x) ∈ GL₂(R): a homomorphism.

The answer is the verdict. ``check`` tests φ(x + y) = φ(x)φ(y) on −6…6 with numpy.
"""

import numpy as np

PARAMS = {"b": 2.0}
ANSWER = "homomorphism"
VARIANTS = [{"b": -1.0}, {"b": 0.5}, {"b": 3.0}]


def solve(b=2.0):
    return "homomorphism" if b != 0 else "not a homomorphism"


def check(b=2.0):
    def phi(x):
        return b ** x * np.eye(2)

    ok = all(np.allclose(phi(x + y), phi(x) @ phi(y)) for x in range(-6, 7) for y in range(-6, 7))
    return "homomorphism" if ok else "not a homomorphism"
