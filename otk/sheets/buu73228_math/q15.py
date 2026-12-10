"""ข้อ 7 — f = |x − 1| + 2: the difference quotient (f(1 + h) − f(1))/h = |h|/h is −1 from the left and 1 from the right, so f′(1) does
not exist.

The answer is (verdict, left derivative, right derivative) for k|x − a| + c. ``check`` evaluates the quotients."""

PARAMS = {'k': 1.0, 'a': 1.0, 'c': 2.0}
ANSWER = ("DNE", -1.0, 1.0)
VARIANTS = [{'k': 3.0}, {'a': -2.0}, {'k': 0.5, 'c': -1.0}]
TOL = 1e-6


def solve(k=1.0, a=1.0, c=2.0):
    return ("DNE" if k != 0 else 0.0, -k, k)


def check(k=1.0, a=1.0, c=2.0):
    f = lambda x: k * abs(x - a) + c
    h = 1e-6
    lf, r = (f(a - h) - f(a)) / -h, (f(a + h) - f(a)) / h
    return ("DNE" if abs(lf - r) > 1e-6 else lf, round(lf, 6), round(r, 6))
