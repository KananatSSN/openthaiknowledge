"""ข้อ 30 — b = −6 and a = 5; the integral is f′ + f = 5x³ + 9x² − 10x + c.

``check`` compares each option's rise with the area found by Simpson's rule, exact for a quadratic."""
from fractions import Fraction as F

PARAMS = {'second': -12, 'slope': 5}
ANSWER = '1'
VARIANTS = [{'second': 12}]
_O = ((5, 9, -10), (5, 9, 10), (5, -9, 10), (5, -9, -10))


def solve(second=-12, slope=5):
    b = F(second, 2)
    a = (slope - 2 - 2 * b) / 3
    mine = (a, b + 3 * a, 2 + 2 * b)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == mine) or 'ไม่มี'


def check(second=-12, slope=5):
    a, b = next((F(a, 3), F(b)) for a in range(-90, 91) for b in range(-30, 31) if 2 * b == second and a + 2 * b + 2 == slope)

    def y(x):
        return 3 * a * x * x + 2 * b * x + 2 + 6 * a * x + 2 * b

    def area(x):
        return x / 6 * (y(F(0)) + 4 * y(x / 2) + y(x))
    return ', '.join(str(i) for i, (p, q, r) in enumerate(_O, 1)
                     if all(area(x) == p * x ** 3 + q * x * x + r * x for x in (F(1), F(2), F(-1)))) or 'ไม่มี'
