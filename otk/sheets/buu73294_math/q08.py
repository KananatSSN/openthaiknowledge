"""ข้อ 8 — at −∞, √(16x² + 1) ~ −4x, so (x − 4x)/(5 − 6x) → (−3x)/(−6x) = 1/2.

The answer is the limit at −∞ of (x + √(ax² + 1))/(5 − 6x), which is (1 − √a)/(−6). ``check`` evaluates at large negative x."""

PARAMS = {'a': 16.0}
ANSWER = 0.5
VARIANTS = [{'a': 4.0}, {'a': 1.0}, {'a': 49.0}]
TOL = 1e-6


def solve(a=16.0):
    return (1 - a ** 0.5) / -6


def check(a=16.0):
    x = -1e9
    return (x + (a * x * x + 1) ** 0.5) / (5 - 6 * x)
