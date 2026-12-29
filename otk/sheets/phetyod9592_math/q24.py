"""ข้อ 24 — (a − c)(b − d) = (a − b)(c − d) − (b − c)(d − a), so the ratio is 1 + 100 = 101.

``check`` takes a = 0, b = 1, c = 3 and solves for d."""
from fractions import Fraction

PARAMS = {'q': 100}
ANSWER = 101
VARIANTS = [{'q': 50}]


def solve(q=100):
    return 1 + q


def check(q=100):
    a, b, c, d = 0, 1, 3, Fraction(3 * q, q - 2)
    assert (a - b) * (c - d) / ((b - c) * (d - a)) == Fraction(-1, q)
    return (a - c) * (b - d) / ((a - b) * (c - d))
