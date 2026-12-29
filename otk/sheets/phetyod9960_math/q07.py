"""ข้อ 7 — f(t) = t − 2, so −4 + 3 + 7 = 6.

``check`` puts x = 3 and x = −4 into the given rule."""
PARAMS = {'c': 7}
ANSWER = 6
VARIANTS = [{'c': 10}]


def solve(c=7):
    return (-2 - 2) + (5 - 2) + c


def check(c=7):
    values = {1 - x: -(1 + x) for x in range(-10, 11)}
    return values[-2] + values[5] + c
