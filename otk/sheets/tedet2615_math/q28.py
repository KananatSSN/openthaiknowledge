"""ข้อ 28 — 91 − 21 − 15 = 55 = [10].

``check`` adds until the sum is reached; a, b and c are 13, 6 and 5."""
from math import isqrt

PARAMS = {'a': 13, 'b': 6, 'c': 5}
ANSWER = 10
VARIANTS = [{'a': 8, 'b': 5, 'c': 5}]


def solve(a=13, b=6, c=5):
    total = a * (a + 1) // 2 - b * (b + 1) // 2 - c * (c + 1) // 2
    k = isqrt(2 * total)
    return k if k * (k + 1) == 2 * total else None


def check(a=13, b=6, c=5):
    left = sum(range(1, a + 1)) - sum(range(1, b + 1)) - sum(range(1, c + 1))
    k = 0
    while left > 0:
        k += 1
        left -= k
    return k if left == 0 else None

