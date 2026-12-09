"""ข้อ 11.2 — Ker φ for φ(x) = b^x·I (b = 2): b^x = 1 only at x = 0, so Ker φ = {0} (for b = −1 it is 2Z, for b = 1 all of Z).

The answer is d with Ker φ = dZ (d = 0 for {0}). ``check`` takes the gcd of the kernel elements on −40…40.
"""

from math import gcd

import numpy as np

PARAMS = {"b": 2.0}
ANSWER = 0
VARIANTS = [{"b": -1.0}, {"b": 1.0}, {"b": 3.0}]


def solve(b=2.0):
    return {1.0: 1, -1.0: 2}.get(b, 0)


def check(b=2.0):
    g = 0
    for x in range(-40, 41):
        if np.allclose(b ** x * np.eye(2), np.eye(2)):
            g = gcd(g, x)
    return g
