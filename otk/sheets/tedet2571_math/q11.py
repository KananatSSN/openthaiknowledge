"""ข้อ 11 — Multiples of 27 less multiples of 81.

``check`` divides every number by 3; k is the index 3."""
PARAMS = {'k': 3}
ANSWER = 23
VARIANTS = [{'k': 2}]


def solve(k=3):
    f = lambda d: 999 // d - 99 // d
    return f(3 ** k) - f(3 ** (k + 1))


def check(k=3):
    n = 0
    for x in range(100, 1000):
        e = 0
        while x % 3 == 0:
            x //= 3
            e += 1
        n += e == k
    return n

