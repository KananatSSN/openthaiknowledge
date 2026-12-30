"""ข้อ 1 — 5 of 8 parts fail: 704 · 5/8 = 440.

``check`` counts groups of eight; n is the 704."""
PARAMS = {'n': 704}
ANSWER = 440
VARIANTS = [{'n': 640}]


def solve(n=704):
    return n * 5 // 8


def check(n=704):
    fail = 0
    while n:
        n, fail = n - 8, fail + 8 - 3
    return fail

