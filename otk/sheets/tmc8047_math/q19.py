"""ข้อ 19 — 79 ± 30√6 = (3√6 ± 5)², so a = 6√6 is not whole and b = 10 is.

``check`` computes the roots; p and q are the 79 and the 30."""
from math import isqrt, sqrt

PARAMS = {'p': 79, 'q': 30}
ANSWER = (False, True)
VARIANTS = [{'p': 15, 'q': 6}, {'p': 7, 'q': 2}]


def solve(p=79, q=30):
    root = isqrt(p * p - 6 * q * q)
    assert root ** 2 == p * p - 6 * q * q
    return tuple(isqrt(v) ** 2 == v for v in (2 * p + 2 * root, 2 * p - 2 * root))


def check(p=79, q=30):
    u, v = sqrt(p + q * sqrt(6)), sqrt(p - q * sqrt(6))
    return tuple(abs(x - round(x)) < 1e-9 for x in (u + v, u - v))

