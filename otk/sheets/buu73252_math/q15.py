"""ข้อ 15 — ความเป็นอิสระเชิงเส้นของ 1, x², e^{rx} (r = 1): W = det[[1, x², e^{rx}], [0, 2x, r e^{rx}], [0, 2, r²e^{rx}]]
= 2r e^{rx}(r x − 1) = 2eˣ(x − 1), not identically zero, so they are independent.

The answer is (independent, W(0), W(2)) = (True, −2, 2e²). ``check`` builds the Wronskian matrix from finite differences
and takes numpy determinants.
"""

import math

import numpy as np

PARAMS = {"r": 1.0}
ANSWER = (True, -2.0, 2 * math.e ** 2)
VARIANTS = [{"r": 2.0}, {"r": -1.0}, {"r": 0.5}]
TOL = 1e-5
NOTE = ("The paper prints no answer. With g ≡ 0 the general solution is y = c₁ + c₂x² + c₃eˣ; with g ≢ 0 the three "
        "given solutions only supply the two homogeneous solutions x² − 1 and eˣ − 1, too few for a third-order general "
        "solution.")


def solve(r=1.0):
    def w(x):
        return 2 * r * math.exp(r * x) * (r * x - 1)

    return (True, w(0.0), w(2.0))


def check(r=1.0):
    h = 1e-3
    fs = (lambda x: 1.0, lambda x: x * x, lambda x: math.exp(r * x))

    def w(x):
        rows = [[f(x) for f in fs],
                [(f(x + h) - f(x - h)) / (2 * h) for f in fs],
                [(f(x + h) - 2 * f(x) + f(x - h)) / (h * h) for f in fs]]
        return float(np.linalg.det(np.array(rows)))

    return (any(abs(w(x)) > 1e-6 for x in (0.0, 0.5, 2.0)), w(0.0), w(2.0))
