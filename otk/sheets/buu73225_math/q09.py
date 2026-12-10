"""ข้อ 9 — f = x (x ≤ 1), m x − (m − 1) (x > 1) (m = 2) โดยนิยาม ที่ x = 1: the left quotient is 1, the right one m = 2, so f′(1) ไม่มีค่า.

The answer is ("DNE", 1, m) (or "exists" when m = 1). ``check`` evaluates the one-sided difference quotients.
"""

PARAMS = {"m": 2.0}
ANSWER = ("DNE", 1.0, 2.0)
VARIANTS = [{"m": 1.0}, {"m": -3.0}, {"m": 0.5}]
TOL = 1e-6


def solve(m=2.0):
    return ("DNE" if m != 1 else "exists", 1.0, m)


def check(m=2.0):
    def f(x):
        return x if x <= 1 else m * x - (m - 1)

    h = 1e-7
    left, right = (f(1 - h) - f(1)) / -h, (f(1 + h) - f(1)) / h
    return ("DNE" if abs(left - right) > 1e-5 else "exists", left, right)
