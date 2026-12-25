"""ข้อ 6 — g(x) = (x − 1)/2, f(x) = 8x − 1, f⁻¹(x) = (x + 1)/8. ก: both sides are (x + 1)/2. ข: both sides are (x + 1)/8 + 1.
Both are right.

(f ∘ g)(x) = 4x + q, and the constants 4, 1 and 1 of the two claims are ``k``, ``c1``, ``c2``. ``check`` inverts the functions
through two values and tests several x."""
from fractions import Fraction

PARAMS = {'q': -5, 'k': 4, 'c1': 1, 'c2': 1}
ANSWER = 'กข'
VARIANTS = [{'k': 3}, {'c2': 2}, {'q': 3}]


def solve(q, k, c1, c2):
    # f(x) = 8x + 4 + q; ก: k(x − 4 − q)/8 = (x − 1)/2 + c1; ข: (x − 1)/8 − (4 + q)/4 + 1 = (x − 4 − q)/8 + c2
    first = k == 4 and Fraction(-4 - q, 2) == Fraction(-1, 2) + c1
    second = Fraction(-1, 8) - Fraction(4 + q, 4) + 1 == Fraction(-4 - q, 8) + c2
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'


def check(q, k, c1, c2):
    def inverse(h):                                      # of a linear function
        return lambda y: Fraction(y - h(0)) / (h(1) - h(0))
    g_inv = lambda x: 2 * x + 1
    g = inverse(g_inv)
    f = lambda x: 4 * g_inv(Fraction(x)) + q             # f(x) = (f ∘ g)(g⁻¹(x))
    f_inv = inverse(f)
    xs = [Fraction(j, 3) for j in range(-9, 10)]
    first = all(k * f_inv(g(2 * x + 1)) == g(x) + c1 for x in xs)
    second = all(g_inv(f_inv(g(x))) == f_inv(x) + c2 for x in xs)
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'
