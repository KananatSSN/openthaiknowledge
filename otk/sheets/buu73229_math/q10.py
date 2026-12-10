"""ข้อ 10 — f = x² − 1 (x < 2), m x − 5 (x ≥ 2) (m = 4): f is continuous at 2 (3 = 2m − 5) and both one-sided derivatives are 4, so
f′(2) = 4.

The answer is ("exists", 4) — or ("DNE", left, right) when a variant breaks the match. ``check`` evaluates the one-sided
difference quotients.
"""

PARAMS = {"m": 4.0}
ANSWER = ("exists", 4.0)
VARIANTS = [{"m": 3.0}, {"m": 5.0}, {"m": 4.5}]
TOL = 1e-5


def solve(m=4.0):
    if 2 * m - 5 != 3:
        return ("DNE", "inf" if 2 * m - 5 > 3 else "-inf", m)
    return ("exists", 4.0) if m == 4 else ("DNE", 4.0, m)


def check(m=4.0):
    def f(x):
        return x * x - 1 if x < 2 else m * x - 5

    left_q = [(f(2 - h) - f(2)) / -h for h in (1e-4, 1e-7)]
    right = (f(2 + 1e-7) - f(2)) / 1e-7
    if abs(left_q[1]) > 100 * abs(left_q[0]) + 1:
        return ("DNE", "inf" if left_q[1] > 0 else "-inf", right)
    left = left_q[1]
    return ("exists", (left + right) / 2) if abs(left - right) < 1e-5 else ("DNE", left, right)
