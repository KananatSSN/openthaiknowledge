"""ข้อ 14 — the first two add to 3y + 2z = 0, and the third less twice the first is 3y + (a − 6)z = 6 − 2b: a = 8 and b = 3, so 803.

``k`` and ``c`` are the 5 and 6 of the last equation. ``check`` uses determinants."""
from fractions import Fraction

PARAMS = {'k': 5, 'c': 6}
ANSWER = 803
VARIANTS = [{'c': 10}, {'k': 8}, {'k': -1, 'c': 7}]


def solve(k, c):
    return 100 * (6 + Fraction(2 * (k - 2), 3)) + Fraction(c, 2)


def check(k, c):
    def det(M):
        (p, q, r), (s, t, u), (v, w, x) = M
        return p * (t * x - u * w) - q * (s * x - u * v) + r * (s * w - t * v)

    def zero(g):                                          # of a straight-line function
        return Fraction(-g(0), g(1) - g(0))
    a = zero(lambda a: det(((2, 1, 3), (-2, 2, -1), (4, k, a))))
    b = zero(lambda b: det(((2, 1, b), (-2, 2, -b), (4, k, c))))
    assert det(((2, b, 3), (-2, -b, -1), (4, c, a))) == 0 == det(((b, 1, 3), (-b, 2, -1), (c, k, a)))
    return 100 * a + b
