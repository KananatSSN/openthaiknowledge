"""ข้อ 5 — nine odd pairs give (1 + 3 + 5)² = 81 and the others 252 − 54 = 198: E = 279/36 = 7.75, 100E = 775.

``n`` is the even number of faces. ``check`` lists all throws."""
from fractions import Fraction

PARAMS = {'n': 6}
ANSWER = 775
VARIANTS = [{'n': 4}, {'n': 8}, {'n': 20}]


def solve(n):
    m = n // 2                                            # odd faces, with the sum m²
    return 100 * Fraction(m ** 4 + n * n * (n + 1) - 2 * m ** 3, n * n)


def check(n):
    score = [a * b if a % 2 and b % 2 else a + b for a in range(1, n + 1) for b in range(1, n + 1)]
    return Fraction(100 * sum(score), n * n)
