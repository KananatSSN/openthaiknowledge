"""ข้อ 19 — y = (k x/(x − x²))ⁿ (k = 3, n = 9) = (k/(1 − x))ⁿ for x ≠ 0: y′ = n kⁿ/(1 − x)^{n+1} = 177147/(1 − x)¹⁰.

The answer is y′ at x = -0.5, 0.3, 0.5. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""


from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 3.0, "n": 9}
XS = (-0.5, 0.3, 0.5)
VARIANTS = [{"k": 1.0}, {"n": 2}, {"k": 2.0, "n": 4}]
TOL = 1e-6


def _y(k=3.0, n=9):
    return lambda x: (k * x / (x - x * x)) ** n


def solve(k=3.0, n=9):
    return tuple(n * k ** n / (1 - x) ** (n + 1) for x in XS)


def check(k=3.0, n=9):
    return tuple(deriv(_y(k, n), x) for x in XS)


ANSWER = solve()
