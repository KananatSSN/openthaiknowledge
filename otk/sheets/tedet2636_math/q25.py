"""ข้อ 25 — 28 · 34 = 952.

``check`` follows the last digit; n is the 28."""
PARAMS = {'n': 28}
ANSWER = 2
VARIANTS = [{'n': 27}]


def solve(n=28):
    return n * 34 % 10


def check(n=28):
    d = 0
    for _ in range(n):
        d = (d + 4) % 10
    return d

