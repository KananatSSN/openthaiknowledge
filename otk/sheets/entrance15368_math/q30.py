"""ข้อ 30 — 3y is a cube first at 27.

``check`` counts y up."""
PARAMS = {'n': 3}                               # how many numbers in a row
ANSWER = 9
VARIANTS = [{'n': 5}, {'n': 7}]


def solve(n=3):
    return n * n                                # n·y = n³ for a prime n


def check(n=3):
    y = n // 2 + 1
    while round((n * y) ** (1 / 3)) ** 3 != sum(range(y - n // 2, y + n // 2 + 1)):
        y += 1
    return y
