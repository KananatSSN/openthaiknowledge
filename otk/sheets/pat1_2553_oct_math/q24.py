"""ข้อ 24 — E = 1 and F = 0: 42 + 63 = 43 + 62 = 105 are the only sums, so AB is 42, 43, 62 or 63; the prime is 43 and A + B = 7.

``k`` is None for a prime AB, or a number that divides AB. ``check`` tries all orders of the digits."""
from itertools import permutations

PARAMS = {'k': None}
ANSWER = 7
VARIANTS = [{'k': 9}, {'k': 31}, {'k': 14}]


def fits(n, k):
    return all(n % p for p in range(2, n)) if k is None else n % k == 0


def solve(k):
    out = set()
    for G in range(2, 7):
        for ab in range(21, 66):
            digits = f'{ab}{100 + G - ab}{G}'
            if sorted(digits) == list('23456') and fits(ab, k):
                out.add(sum(map(int, str(ab))))
    return out.pop() if len(out) == 1 else None


def check(k):
    out = {a + b for a, b, c, d, e, g in permutations(range(1, 7))
           if 10 * a + b + 10 * c + d == 100 * e + g and fits(10 * a + b, k)}
    return out.pop() if len(out) == 1 else None
