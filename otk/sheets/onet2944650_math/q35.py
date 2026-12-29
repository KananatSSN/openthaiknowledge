"""ข้อ 35 — 11/4 + 8 = 10.75 and 20/4 − 12 = −7.

``check`` works in quarters."""
PARAMS = {'x': -11}
ANSWER = 3.75
VARIANTS = [{'x': -7}]


def f(x):
    return x / 4 - 12 if x >= 10 else -x / 4 + 8


def solve(x=-11):
    return f(x) + f(20)


def check(x=-11):
    return ((-x + 32) + (20 - 48)) / 4
