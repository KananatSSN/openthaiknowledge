"""ข้อ 8 — a = 2 and 10 = 6 + b gives b = 4: together 6.

``check`` walks along the line from the point; x is the 3."""
PARAMS = {'x': 3}
ANSWER = 6
VARIANTS = [{'x': 4}]


def solve(x=3):
    return 2 + 10 - 2 * x


def check(x=3):
    y = 10
    for _ in range(x):                                          # back to x = 0, two down for each step
        y -= 2
    return y + 2

