"""ข้อ 34 — cosec(1/x) is a little more than x, so each step adds 1: 2557 + 2014 = 4571.

``x`` and ``times`` are the two numbers. ``check`` computes the steps."""
import math

PARAMS = {'x': 2557, 'times': 2014}
ANSWER = 4571
VARIANTS = [{'x': 1}, {'times': 10}, {'x': 100, 'times': 57}]


def solve(x, times):
    # x < 1/sin(1/x) < x + 1 for x ≥ 1
    return x + times


def check(x, times):
    for _ in range(times):
        x = math.ceil(1 / math.sin(1 / x))
    return x
