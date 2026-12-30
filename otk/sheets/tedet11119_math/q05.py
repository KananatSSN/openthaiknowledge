"""ข้อ 5 — 38 − 10.

``check`` counts the boxes of two medals between the ends of the bars; c is the number for China."""
PARAMS = {'c': 38}
ANSWER = 28
VARIANTS = [{'c': 36}]


def solve(c=38):
    return c - 10


def check(c=38):
    return 2 * len(range(10, c, 2))

