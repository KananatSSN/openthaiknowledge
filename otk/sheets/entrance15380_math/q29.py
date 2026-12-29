"""ข้อ 29 — for positive x and y the product (10 − y)y² is greatest at y = 20/3, x = 10/3.

Over all real numbers xy² has no greatest value (take x large and y negative); the paper means positive ones.
``check`` scans in thousandths."""
from fractions import Fraction as F

PARAMS = {'total': 10}
ANSWER = '3'
VARIANTS = [{'total': 9}, {'total': 3}]
_I = ((0, 2, 7, 9), (1, 3, 6, 8), (2, 4, 5, 7), (3, 5, 4, 6))


def _pick(x, y):
    return ', '.join(str(i) for i, (a, b, c, d) in enumerate(_I, 1) if a < x < b and c < y < d) or 'ไม่มี'


def solve(total=10):
    return _pick(F(total, 3), F(2 * total, 3))


def check(total=10):
    n = 1000 * total
    k = max(range(n + 1), key=lambda i: i * (n - i) ** 2)
    return _pick(k / 1000, (n - k) / 1000)
