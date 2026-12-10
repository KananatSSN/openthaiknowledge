"""ข้อ 17 — lim_{(x,y)→(0,0)} x³y/(x⁶ + y²) หาค่าไม่ได้: along y = m x³ the quotient is m/(1 + m²), which depends on m
(0 along y = 0, 1/2 along y = x³).

A "show that" item; the answer records ("DNE", value along y = 0, value along y = m x³) with m = 1. ``check`` evaluates
the quotient along both paths close to the origin.
"""

PARAMS = {"m": 1.0}
ANSWER = ("DNE", 0.0, 0.5)
VARIANTS = [{"m": 2.0}, {"m": -1.0}, {"m": 0.5}]
TOL = 1e-9
NOTE = "A 'show that' item; recorded as two paths with different limits."


def solve(m=1.0):
    return ("DNE", 0.0, m / (1 + m * m))


def check(m=1.0):
    def q(x, y):
        return x ** 3 * y / (x ** 6 + y * y)

    x = 1e-3
    a, b = q(x, 0.0), q(x, m * x ** 3)
    return ("DNE" if abs(a - b) > 1e-6 else "exists", a, b)
