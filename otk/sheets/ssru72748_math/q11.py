"""ข้อ 11.1 — φ(x) = c·[[cos x, sin x], [−sin x, cos x]] (c = 1): rotations add angles, so φ(x + y) = φ(x)φ(y) — a homomorphism (for
c ≠ 1, c² ≠ c and it is not).

The answer is the verdict. ``check`` tests φ(x + y) = φ(x)φ(y) at random points with numpy.
"""

import math
import random

import numpy as np

PARAMS = {"c": 1.0}
ANSWER = "homomorphism"
VARIANTS = [{"c": 2.0}, {"c": -1.0}, {"c": 0.5}]


def solve(c=1.0):
    return "homomorphism" if c * c == c and c != 0 else "not a homomorphism"


def check(c=1.0):
    def phi(x):
        return c * np.array([[math.cos(x), math.sin(x)], [-math.sin(x), math.cos(x)]])

    rng = random.Random(8)
    ok = all(np.allclose(phi(x + y), phi(x) @ phi(y)) for x, y in ((rng.uniform(-5, 5), rng.uniform(-5, 5)) for _ in range(60)))
    return "homomorphism" if ok else "not a homomorphism"
