"""ข้อ 7 — lim_{x→−1} f, f = 3x + 2 (x ≤ −1), x² − 1 (x > −1): the left limit is −1, the right limit 0, so ไม่มีลิมิต.

The answer is ("DNE", −1, 0), the one-sided limits. ``check`` evaluates on each side.
"""

PARAMS = {"m": 3.0}
ANSWER = ("DNE", -1.0, 0.0)
VARIANTS = [{"m": 1.0}, {"m": 2.0}, {"m": -1.0}]
TOL = 1e-6


def solve(m=3.0):
    """Left piece m x + 2: the left limit is 2 − m; it matches the right limit 0 only when m = 2."""
    left = 2 - m
    return ("DNE" if left != 0 else "exists", left, 0.0)


def check(m=3.0):
    def f(x):
        return m * x + 2 if x <= -1 else x * x - 1

    left, right = f(-1 - 1e-9), f(-1 + 1e-9)
    return ("DNE" if abs(left - right) > 1e-6 else "exists", left, right)
