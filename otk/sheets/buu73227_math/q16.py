"""ข้อ 16 — f = (x³ − 9x)/(x − 3) (x ≠ 3), (√(1 + x) − 1)/(2x − 3) (x = 3): lim_{x→3} x(x + 3) = 18, f(3) = (2 − 1)/3 = 1/3:
ไม่ต่อเนื่อง.

The answer is (continuous, limit, f(3)) = (False, 18, 1/3). ``check`` evaluates on both sides of 3.
"""

import math

PARAMS = {"a": 3.0}
ANSWER = (False, 18.0, 1 / 3)
VARIANTS = [{"a": 0.0}, {"a": -1.0}, {"a": 8.0}]
TOL = 1e-6


def solve(a=3.0):
    """At x = a the quotient (x³ − a²x)/(x − a) = x(x + a) tends to 2a²; the special value uses the same formula."""
    value = (math.sqrt(1 + a) - 1) / (2 * a - 3)
    return (abs(2 * a * a - value) < 1e-12, 2 * a * a, value)


def check(a=3.0):
    def f(x):
        return (x ** 3 - a * a * x) / (x - a) if x != a else (math.sqrt(1 + x) - 1) / (2 * x - 3)

    left, right = f(a - 1e-7), f(a + 1e-7)
    lim = (left + right) / 2
    return (abs(left - right) < 1e-5 and abs(lim - f(a)) < 1e-5, lim, f(a))
