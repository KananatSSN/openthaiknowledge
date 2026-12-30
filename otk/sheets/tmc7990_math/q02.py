"""ข้อ 2 — 121 is a square itself, so only the exponents of 120 and 122 must be even: option A.

``check`` takes the exact whole square root; b is the middle base 121."""
from math import isqrt

PARAMS = {'b': 121}
ANSWER = 'A'
VARIANTS = [{'b': 123}]


def solve(b=121):
    def even(n, k):
        return k % 2 == 0 or isqrt(n) ** 2 == n
    # 120 · 122, 120 · 123, 122 · 123 and 120 · 122 · 123 are not squares
    es = ((120, 121, 122), (120, 122, 121), (121, 120, 122), (122, 120, 121), (121, 122, 120))
    return ', '.join(k for k, e in zip('ABCDE', es) if all(even(n, j) for n, j in zip((120, b, 122), e))) or 'ไม่มี'


def check(b=121):
    good = []
    for k, (p, q, r) in zip('ABCDE', ((120, 121, 122), (120, 122, 121), (121, 120, 122), (122, 120, 121), (121, 122, 120))):
        n = 120 ** p * b ** q * 122 ** r
        if isqrt(n) ** 2 == n:
            good.append(k)
    return ', '.join(good) or 'ไม่มี'
