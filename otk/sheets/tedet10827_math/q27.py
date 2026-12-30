"""ข้อ 27 — 8 · 1, 8 · 3, …, 8 · 11.

``check`` divides every number; k is the 3."""
PARAMS = {'k': 3}
ANSWER = 6
VARIANTS = [{'k': 2}]


def solve(k=3):
    return 99 // 2 ** k - 99 // 2 ** (k + 1)


def check(k=3):
    n = 0
    for v in range(1, 100):
        e = 0
        while v % 2 == 0:
            v //= 2
            e += 1
        n += e == k
    return n

