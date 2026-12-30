"""ข้อ 25 — 18, 42 and 66 − 6.

``check`` solves the sentences one after another by trying; s is the 6."""
PARAMS = {'s': 6}
ANSWER = 60
VARIANTS = [{'s': 5}]


def solve(s=6):
    square = 3 * s
    circle = 2 * square + 6
    return circle + s + square - 6


def check(s=6):
    square = s + s + s
    circle = next(v for v in range(500) if square + square == v - 6)
    return next(v for v in range(500) if circle + s + square == v + 6)

