"""ข้อ 7 — 4th from the left and 8th from the right: 4 + 8 − 1 = 11 children.

The answer is a + b − 1. ``check`` builds the row and finds the position from both ends."""

PARAMS = {'a': 4, 'b': 8}
ANSWER = 11
VARIANTS = [{'b': 5}, {'a': 7}, {'a': 1, 'b': 1}]


def solve(a=4, b=8):
    return a + b - 1


def check(a=4, b=8):
    for n in range(1, 1000):
        if n - a + 1 == b:
            return n
    return None
