"""ข้อ 32 — The ½x³ terms cancel: P + Q = 2x⁵ + 3x − 4.

The answer is the coefficients (x⁵, x³, x, 1). ``check`` recovers them from values of P + Q."""
from fractions import Fraction

PARAMS = {'p3': Fraction(1, 2), 'q3': Fraction(-1, 2)}
ANSWER = (2, 0, 3, -4)
VARIANTS = [{'p3': Fraction(1)}, {'q3': Fraction(3, 2)}, {'p3': Fraction(-2), 'q3': Fraction(5)}]


def solve(p3=Fraction(1, 2), q3=Fraction(-1, 2)):
    return (2, p3 + q3, 2 + 1, 6 - 10)


def check(p3=Fraction(1, 2), q3=Fraction(-1, 2)):
    def f(x):
        return (p3 * x ** 3 + 2 * x + 6) + (2 * x ** 5 + q3 * x ** 3 + x - 10)

    constant = f(0)
    g = [Fraction(f(x) - constant, x) for x in (1, 2, 3)]        # c5·u² + c3·u + c1 at u = 1, 4, 9
    slope1, slope2 = (g[1] - g[0]) / 3, (g[2] - g[1]) / 5
    c5 = (slope2 - slope1) / 8
    c3 = slope1 - 5 * c5
    return (c5, c3, g[0] - c5 - c3, constant)
