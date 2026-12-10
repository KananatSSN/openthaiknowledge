"""ข้อ 10 — f = (1 − x²)/(1 − x) (x < 1), m x (x ≥ 1) (m = 2) ที่ x = 1: the left limit is lim (1 + x) = 2, the right limit and
f(1) are m = 2: ต่อเนื่อง.

The answer is (continuous, left limit, right limit, f(1)) = (True, 2, 2, 2). ``check`` evaluates one-sidedly.
"""

PARAMS = {"m": 2.0}
ANSWER = (True, 2.0, 2.0, 2.0)
VARIANTS = [{"m": 3.0}, {"m": 1.0}, {"m": -2.0}]
TOL = 1e-6


def solve(m=2.0):
    return (m == 2.0, 2.0, m, m)


def check(m=2.0):
    def f(x):
        return (1 - x * x) / (1 - x) if x < 1 else m * x

    left, right, value = f(1 - 1e-9), f(1 + 1e-9), f(1.0)
    return (abs(left - right) < 1e-6 and abs(left - value) < 1e-6, left, right, value)
