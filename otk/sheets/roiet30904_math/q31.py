"""ข้อ 31 — 10k baht for 8 notebooks at k and 3 rulers: each ruler costs 2k/3 (recorded as the coefficient 2/3).

The answer is the ruler price as a multiple of k. ``check`` tries k = 3 and divides."""

from fractions import Fraction

PARAMS = {'total': 10, 'books': 8, 'rulers': 3}
ANSWER = 2 / 3
VARIANTS = [{'total': 12}, {'rulers': 4}, {'books': 5, 'total': 11}]
TOL = 1e-12


def solve(total=10, books=8, rulers=3):
    return float(Fraction(total - books, rulers))


def check(total=10, books=8, rulers=3):
    k = 3 * rulers
    return (total * k - books * k) / rulers / k
