"""ข้อ 37 — with x = (u − 3)/2: g(u) = (u − 3)³ + 11(u − 3)² + 40(u − 3) + 48 = u³ + 2u² + u. ∫₀⁶ (2g + 3) = 2(324 + 144 + 18) + 18 = 990.

(g ∘ f)(x) has the coefficients ``c``. ``check`` takes g values straight from g(f(x)) and uses Simpson's rule."""
from fractions import Fraction

PARAMS = {'c': (8, 44, 80, 48)}
ANSWER = 990
VARIANTS = [{'c': (0, 4, 0, 0)}, {'c': (8, 0, 0, 1)}, {'c': (16, 4, 2, 0)}]


def solve(c):
    # ∫₀⁶ g(u) du with x = (u − 3)/2 running from −3/2 to 3/2, du = 2 dx: the odd powers cancel
    h = Fraction(3, 2)
    area = 2 * (2 * c[1] * h ** 3 / 3 + 2 * c[3] * h)
    return 2 * area + 18


def check(c):
    def outer(u):                                         # f(g(u))
        x = Fraction(u - 3) / 2
        return 2 * (c[0] * x ** 3 + c[1] * x * x + c[2] * x + c[3]) + 3
    return (outer(0) + 4 * outer(3) + outer(6))           # Simpson, exact for cubics, 6/6 = 1
