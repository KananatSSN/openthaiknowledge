"""ข้อ 8 — f = (x³ − c x²)/x² (x ≠ 0), (10 − x³)/9 (x = 0), c = 9: lim_{x→0} f = lim (x − c) = −c = −9, f(0) = 10/9, so ไม่ต่อเนื่อง.

The answer is (continuous, limit, f(0)) = (False, −9, 10/9). ``check`` evaluates on both sides of 0.
"""

PARAMS = {"c": 9.0}
ANSWER = (False, -9.0, 10 / 9)
VARIANTS = [{"c": -10 / 9}, {"c": 1.0}, {"c": 0.0}]
TOL = 1e-7


def solve(c=9.0):
    return (abs(-c - 10 / 9) < 1e-12, -c, 10 / 9)


def check(c=9.0):
    def f(x):
        return (x ** 3 - c * x * x) / (x * x) if x != 0 else (10 - x ** 3) / 9

    left, right = f(-1e-9), f(1e-9)
    lim = (left + right) / 2
    return (abs(left - right) < 1e-6 and abs(lim - f(0.0)) < 1e-6, lim, f(0.0))
