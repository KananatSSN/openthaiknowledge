"""ข้อ 17 — 2 · 3^w first passes 2024 at w = 7 (4374).

The answer is the week. ``check`` multiplies week by week."""

PARAMS = {'start': 2, 'goal': 2024}
ANSWER = 7
VARIANTS = [{'start': 1}, {'goal': 100}, {'start': 5, 'goal': 10000}]


def solve(start=2, goal=2024):
    import math
    w = math.floor(math.log(goal / start, 3)) + 1
    while start * 3 ** (w - 1) > goal:
        w -= 1
    return w


def check(start=2, goal=2024):
    n, w = start, 0
    while n <= goal:
        n *= 3
        w += 1
    return w
