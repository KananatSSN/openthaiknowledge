"""ข้อ 11 — f = 100 (x < −1), x + 2 (x ≥ −1): at x = a = −1.1 f is the constant 100 nearby, so ต่อเนื่อง.

The answer is (continuous, left limit, right limit, f(a)) = (True, 100, 100, 100). ``check`` evaluates one-sidedly.
"""

PARAMS = {"a": -1.1}
ANSWER = (True, 100.0, 100.0, 100.0)
VARIANTS = [{"a": -1.0}, {"a": 0.5}, {"a": -5.0}]
TOL = 1e-6


def solve(a=-1.1):
    if a < -1:
        return (True, 100.0, 100.0, 100.0)
    if a == -1:
        return (False, 100.0, 1.0, 1.0)
    return (True, a + 2, a + 2, a + 2)


def check(a=-1.1):
    def f(x):
        return 100.0 if x < -1 else x + 2

    left, right, value = f(a - 1e-9), f(a + 1e-9), f(a)
    return (abs(left - right) < 1e-6 and abs(right - value) < 1e-6, left, right, value)
