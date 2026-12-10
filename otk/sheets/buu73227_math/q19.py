"""ข้อ 19 — f = a/(3x − 1) (a = 2) โดยนิยาม: (f(x + h) − f(x))/h = −3a/((3x + 3h − 1)(3x − 1)) → −3a/(3x − 1)² = −6/(3x − 1)².

The answer is f′ at x = 0, 1, 2. ``check`` evaluates the difference quotient with h = 10⁻⁷.
"""

PARAMS = {"a": 2.0}
XS = (0.0, 1.0, 2.0)
VARIANTS = [{"a": 1.0}, {"a": -3.0}, {"a": 0.5}]
TOL = 1e-5


def solve(a=2.0):
    return tuple(-3 * a / (3 * x - 1) ** 2 for x in XS)


def check(a=2.0):
    h = 1e-7
    return tuple((a / (3 * (x + h) - 1) - a / (3 * x - 1)) / h for x in XS)


ANSWER = solve()
