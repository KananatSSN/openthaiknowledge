"""ข้อ 9 — d/dx(c/x) by the definition (c = 3): (c/(x + h) − c/x)/h = −c/(x(x + h)) → −c/x² = −3/x².

The answer is the derivative at x = 1, 2: (−3, −3/4). ``check`` evaluates the difference quotient at h = 10⁻⁴, 5·10⁻⁵ and
extrapolates to h = 0.
"""

PARAMS = {"c": 3.0}
XS = (1.0, 2.0)
ANSWER = (-3.0, -0.75)
VARIANTS = [{"c": 1.0}, {"c": -2.0}, {"c": 0.5}]
TOL = 1e-7


def solve(c=3.0):
    return tuple(-c / x ** 2 for x in XS)


def check(c=3.0):
    def q(x, h):
        return (c / (x + h) - c / x) / h

    return tuple(2 * q(x, 5e-5) - q(x, 1e-4) for x in XS)
