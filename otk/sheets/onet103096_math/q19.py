"""ข้อ 19 — 10 + 12 + … = n(9 + n) = 630 gives n = 21 days.

``check`` pays day by day."""
import math

PARAMS = {'debt': 630, 'first': 10, 'step': 2}
ANSWER = 21
VARIANTS = [{'debt': 360}, {'debt': 245, 'step': 10, 'first': 5}, {'debt': 400, 'first': 1}]


def solve(debt=630, first=10, step=2):
    # (step/2)n² + (first − step/2)n − debt = 0
    a, b = step / 2, first - step / 2
    return (-b + math.sqrt(b * b + 4 * a * debt)) / (2 * a)


def check(debt=630, first=10, step=2):
    days, pay = 0, first
    while debt > 0:
        days, debt, pay = days + 1, debt - pay, pay + step
    assert debt == 0
    return days
