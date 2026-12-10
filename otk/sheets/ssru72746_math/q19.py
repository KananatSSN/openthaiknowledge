"""ข้อ 14.1 — φ(x) = diag(x, kx) (k = 1, the printed xI): φ(x + y) = φ(x) + φ(y) always, φ(xy) = φ(x)φ(y) needs k = k², so for k = 1 it
is a ring homomorphism.

The answer is the verdict. ``check`` tests both laws at random points with numpy.
"""

import random

import numpy as np

PARAMS = {"k": 1.0}
ANSWER = "ring homomorphism"
VARIANTS = [{"k": 2.0}, {"k": 0.0}, {"k": -1.0}]


def solve(k=1.0):
    return "ring homomorphism" if k == k * k else "not a ring homomorphism"


def check(k=1.0):
    def phi(x):
        return np.diag([x, k * x])

    rng = random.Random(2)
    for _ in range(50):
        x, y = rng.uniform(-4, 4), rng.uniform(-4, 4)
        if not (np.allclose(phi(x + y), phi(x) + phi(y)) and np.allclose(phi(x * y), phi(x) @ phi(y))):
            return "not a ring homomorphism"
    return "ring homomorphism"
