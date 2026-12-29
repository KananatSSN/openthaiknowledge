"""ข้อ 38 — The slope changes from + to − at x = 2/3, where y = 5/3.

``check`` evaluates on a grid that contains the corners."""
PARAMS = {'c': 3}
ANSWER = 5 / 3
VARIANTS = [{'c': 4}]


def solve(c=3):
    return c - 4 / 3


def check(c=3):
    return max(abs(2 * x - c) - abs(3 * x - 2) for x in (k / 6 for k in range(-600, 601)))
