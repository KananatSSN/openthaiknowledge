"""ข้อ 26 — 96 numbers up to 108 and four more.

``check`` writes the numbers down; n is the place."""
PARAMS = {'n': 100}
ANSWER = 112
VARIANTS = [{'n': 90}]


def solve(n=100):
    return n + (n - 1) // 8


def check(n=100):
    k = written = 0
    while written < n:
        k += 1
        written += k % 9 != 0
    return k

