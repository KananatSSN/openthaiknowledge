"""ข้อ 11.3 — φ(x + m) = φ(x) + φ(m) with φ(x) = b^x·I ((b, m) = (2, 2)): b^x(b^m − 1) = b^m, so 3·2^x = 4 — no integer x.

The answer is the integer x, or "none". ``solve`` takes x = log_b(b^m/(b^m − 1)) and tests it for a whole number; ``check`` searches
x in −50…50 with numpy.
"""

import math

import numpy as np

PARAMS = {"b": 2.0, "m": 2}
ANSWER = "none"
VARIANTS = [{"m": 1}, {"b": 3.0, "m": 1}, {"m": 3}]


def solve(b=2.0, m=2):
    x = math.log(b ** m / (b ** m - 1)) / math.log(b)
    return round(x) if abs(x - round(x)) < 1e-12 else "none"


def check(b=2.0, m=2):
    def phi(x):
        return b ** x * np.eye(2)

    found = [x for x in range(-50, 51) if np.allclose(phi(x + m), phi(x) + phi(m))]
    return found[0] if found else "none"
