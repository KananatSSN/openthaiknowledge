"""ข้อ 3 — lim_{x→∞}(4x² + 2x + 1)/(1 − kx²) (k = 2) = 4/(−k) = −2.

The answer is the limit. ``check`` evaluates at x = 10⁸ and 2·10⁸ and takes one Richardson step in 1/x.
"""

PARAMS = {"k": 2.0}
ANSWER = -2.0
VARIANTS = [{"k": 1.0}, {"k": -4.0}, {"k": 0.5}]
TOL = 1e-8


def solve(k=2.0):
    return -4 / k


def check(k=2.0):
    def g(x):
        return (4 * x * x + 2 * x + 1) / (1 - k * x * x)

    return 2 * g(2e8) - g(1e8)
