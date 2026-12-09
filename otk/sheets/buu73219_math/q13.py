"""ข้อ 13 — f = x²/3 + 7 (x ≤ a), 2x + 1 (x > a) at a = 9: f(9) = 34 = the left limit, but the right limit is 19, so ไม่ต่อเนื่อง.

The answer is (continuous, f(a), left limit, right limit) = (False, 34, 34, 19). ``check`` evaluates one-sidedly.
"""

PARAMS = {"a": 9.0}
ANSWER = (False, 34.0, 34.0, 19.0)
VARIANTS = [{"a": 0.0}, {"a": 3.0}, {"a": 6.0}]
TOL = 1e-6


def solve(a=9.0):
    left, right = a * a / 3 + 7, 2 * a + 1
    return (left == right, left, left, right)


def check(a=9.0):
    def f(x):
        return x * x / 3 + 7 if x <= a else 2 * x + 1

    left, right = f(a - 1e-9), f(a + 1e-9)
    return (abs(left - right) < 1e-6, f(a), left, right)
