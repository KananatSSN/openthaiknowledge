"""ข้อ 12 — 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89.

``check`` draws the squares with the sides of the rectangle; n is the number of the picture."""
PARAMS = {'n': 11}
ANSWER = 89
VARIANTS = [{'n': 10}]


def solve(n=11):
    a, b = 1, 1
    for _ in range(n - 2):
        a, b = b, a + b
    return b


def check(n=11):
    wide, high, side = 1, 1, 1
    for k in range(2, n + 1):
        # even pictures go below, odd ones to the right
        if k % 2 == 0:
            side = wide
            high += side
        else:
            side = high
            wide += side
    return side

