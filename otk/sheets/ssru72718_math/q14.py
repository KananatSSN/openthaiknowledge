"""ข้อ 14 — lim_{x→∞}(2x − 1)(x² + x)/((1 − x)²(3x + 1)) = 2/3 (leading coefficients 2·1 over 1·3).

The answer is the limit. ``check`` evaluates at x = 10⁶ and 2·10⁶ and takes one Richardson step in 1/x.
"""

PARAMS = {"a": 3.0}
ANSWER = 2 / 3
VARIANTS = [{"a": 1.0}, {"a": 2.0}, {"a": 5.0}]
TOL = 1e-8


def solve(a=3.0):
    return 2 / a


def check(a=3.0):
    def g(x):
        return (2 * x - 1) * (x * x + x) / ((1 - x) ** 2 * (a * x + 1))

    return 2 * g(2e6) - g(1e6)
