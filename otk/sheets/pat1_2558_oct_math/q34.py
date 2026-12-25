"""ข้อ 34 — −a + b = −1 and a + b = 5 give a = 3, b = 2. The three parts are −15/4, 4 and 9: 9.25.

The last piece is 3x² + c and the limits are −r and r (r > 1). ``check`` finds a and b by trial and uses Simpson's rule on
each piece."""
from fractions import Fraction

PARAMS = {'c': 2, 'r': 2}
ANSWER = Fraction(37, 4)
VARIANTS = [{'c': 0}, {'r': 3}, {'c': -5, 'r': 4}]


def solve(c, r):
    b = Fraction(3 + c - 1, 2)
    return Fraction(1 - r ** 4, 4) + 2 * b + r ** 3 - 1 + c * (r - 1)


def check(c, r):
    halves = [Fraction(k, 2) for k in range(-40, 41)]
    fits = [(a, b) for a in halves for b in halves if -a + b == (-1) ** 3 and a + b == 3 + c]
    assert len(fits) == 1
    a, b = fits[0]
    simpson = lambda f, u, v: Fraction(v - u, 6) * (f(Fraction(u)) + 4 * f(Fraction(u + v, 2)) + f(Fraction(v)))
    return (simpson(lambda x: x ** 3, -r, -1) + simpson(lambda x: a * x + b, -1, 1)
            + simpson(lambda x: 3 * x * x + c, 1, r))
