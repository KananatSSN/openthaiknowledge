"""ข้อ 14 — 16 + 16 − 4.

``check`` adds the three parts; c is the common part."""
PARAMS = {'c': 4}
ANSWER = 28
VARIANTS = [{'c': 5}]


def solve(c=4):
    return 16 + 16 - c


def check(c=4):
    return (16 - c) + c + (16 - c)

