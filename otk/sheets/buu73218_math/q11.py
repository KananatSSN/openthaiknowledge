"""ข้อ 11 — f′(a) of f = |x − a| by the definition (a = 3): (|h| − 0)/h is 1 for h > 0 and −1 for h < 0, so the one-sided
derivatives differ and f′(a) does not exist.

The answer is ("DNE", −1, 1), the left and right derivatives. ``check`` evaluates the difference quotients.
"""

PARAMS = {"a": 3.0}
ANSWER = ("DNE", -1.0, 1.0)
VARIANTS = [{"a": 0.0}, {"a": -2.0}, {"a": 7.5}]
TOL = 1e-6


def solve(a=3.0):
    return ("DNE", -1.0, 1.0)


def check(a=3.0):
    def q(h):
        return (abs(a + h - a) - abs(a - a)) / h

    left, right = q(-1e-7), q(1e-7)
    return ("DNE" if abs(left - right) > 1e-6 else "exists", left, right)
