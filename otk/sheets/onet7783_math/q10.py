"""ข้อ 10 — 600n² + 1,400n = 88,000 gives n = 11.

``check`` saves month by month."""
import math

PARAMS = {'first': 2000, 'more': 1200, 'goal': 88000}
ANSWER = 11
VARIANTS = [{'goal': 74000}, {'more': 1000, 'goal': 65000}, {'first': 500, 'more': 300, 'goal': 7500}]


def solve(first=2000, more=1200, goal=88000):
    a, b = more / 2, first - more / 2
    return round((-b + math.sqrt(b * b + 4 * a * goal)) / (2 * a), 9)


def check(first=2000, more=1200, goal=88000):
    saved, month, pay = 0, 0, first
    while saved < goal:
        saved, month, pay = saved + pay, month + 1, pay + more
    assert saved == goal
    return month
