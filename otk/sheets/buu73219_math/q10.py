"""ข้อ 10 — lim_{x→∞}(6x² + 3x − 23)/(7x² + x^{1/2}): equal degrees, ratio of leading coefficients 6/7.

The answer is 6/7. ``check`` evaluates at x = 10¹⁰.
"""

PARAMS = {"a": 6.0, "b": 7.0}
ANSWER = 6 / 7
VARIANTS = [{"a": 1.0}, {"b": 2.0}, {"a": -3.0, "b": 5.0}]
TOL = 1e-8


def solve(a=6.0, b=7.0):
    return a / b


def check(a=6.0, b=7.0):
    x = 1e10
    return (a * x * x + 3 * x - 23) / (b * x * x + x ** 0.5)
