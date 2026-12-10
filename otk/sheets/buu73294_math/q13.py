"""ข้อ 11 — f = 2 − x (x < 2), x − 2 (x ≥ 2): the difference quotient at 2 is −1 from the left and 1 from the right, so f′(2) does not exist.

The answer is (verdict, left derivative, right derivative) for a − x (x < a), k(x − a) (x ≥ a). ``check`` evaluates the quotients."""

PARAMS = {'a': 2.0, 'k': 1.0}
ANSWER = ("DNE", -1.0, 1.0)
VARIANTS = [{'k': 3.0}, {'a': -1.0}, {'k': -1.0}]
TOL = 1e-6


def solve(a=2.0, k=1.0):
    return ("DNE" if k != -1 else -1.0, -1.0, k)


def check(a=2.0, k=1.0):
    f = lambda x: a - x if x < a else k * (x - a)
    h = 1e-6
    lf, r = (f(a - h) - f(a)) / -h, (f(a + h) - f(a)) / h
    return ("DNE" if abs(lf - r) > 1e-6 else round(lf, 6), round(lf, 6), round(r, 6))
