"""ข้อ 12 — y = (x − c)² โดยนิยาม (c = 1): ((x + h − c)² − (x − c)²)/h = 2(x − c) + h → 2x − 2c = 2x − 2.

The answer is y′ at x = −1, 0.5, 3. ``check`` evaluates the difference quotient with a small h.
"""

PARAMS = {"c": 1.0}
XS = (-1.0, 0.5, 3.0)
VARIANTS = [{"c": 0.0}, {"c": -2.0}, {"c": 4.0}]
TOL = 1e-6


def solve(c=1.0):
    return tuple(2 * x - 2 * c for x in XS)


def check(c=1.0):
    h = 1e-7
    return tuple(((x + h - c) ** 2 - (x - c) ** 2) / h for x in XS)


ANSWER = solve()
