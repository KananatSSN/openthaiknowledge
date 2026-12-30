"""ข้อ 15 — Row n has 2n − 1 odd numbers, so before row 7 there are 36 numbers and it starts with 2 · 36 + 1 = 73.

``check`` writes the rows; n is the 7."""
PARAMS = {'n': 7}
ANSWER = 73
VARIANTS = [{'n': 9}]


def solve(n=7):
    return 2 * (n - 1) ** 2 + 1


def check(n=7):
    first = 1
    for row in range(1, n):
        first += 2 * (2 * row - 1)
    return first

