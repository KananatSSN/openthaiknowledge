"""ข้อ 6 — Five upright and four level lines are covered.

``check`` takes the visible dots away from all; k is the 5 covered upright lines."""
PARAMS = {'k': 5}
ANSWER = 20
VARIANTS = [{'k': 6}]


def solve(k=5):
    return 4 * k


def check(k=5):
    dots = {(x, y) for x in range(9) for y in range(6)}
    seen = {(x, y) for x, y in dots if y >= 4 or not 2 <= x < 2 + k}
    return len(dots - seen)

