"""ข้อ 27 — The zeros −1 and 5 put the vertex at a = 2, and 9 + b = 0 gives b = −9, so a − b = 11.

f(x) = (x − a)² + b with zeros p and q. ``check`` compares coefficients with (x − p)(x − q)."""
from fractions import Fraction

PARAMS = {'p': -1, 'q': 5}
ANSWER = 11
VARIANTS = [{'q': 3}, {'p': 2, 'q': 9}, {'p': -7, 'q': -1}]


def solve(p=-1, q=5):
    a = Fraction(p + q, 2)
    return a + (q - a) ** 2


def check(p=-1, q=5):
    linear, constant = -(p + q), p * q           # x² − 2ax + a² + b
    a = Fraction(-linear, 2)
    return a - (constant - a * a)
