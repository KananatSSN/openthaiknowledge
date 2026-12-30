"""ข้อ 14 — 8! · 10! · 12! = 2²⁵ · 3¹¹ · 5⁵ · 7³ · 11, so k = 2 · 3 · 5 · 7 · 11 = 2310, none of the options.

``check`` tests k one by one; top is the 12."""
from math import factorial, isqrt

PARAMS = {'top': 12}
ANSWER = 2310
VARIANTS = [{'top': 9}]


def solve(top=12):
    k = 1
    for p in (2, 3, 5, 7, 11):
        e = 0
        for n in (8, 10, top):
            while n:
                n //= p
                e += n
        k *= p ** (e % 2)
    return k


def check(top=12):
    v, k = factorial(8) * factorial(10) * factorial(top), 1
    while isqrt(k * v) ** 2 != k * v:
        k += 1
    return k
