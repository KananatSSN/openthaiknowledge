"""ข้อ 30 — the sum is greatest at x = y, 2/√(1 + 2) = 2√3/3, and comes down towards 1 at the ends: (1, 2√3/3].

2 is ``k``. The answer is the two ends; only the upper one is reached. ``check`` samples x."""
import math

PARAMS = {'k': 2}
ANSWER = (1, 2 * math.sqrt(3) / 3)
TOL = 1e-5
VARIANTS = [{'k': 1}, {'k': 1.5}, {'k': 0.5}]


def solve(k):
    return 1, 2 / math.sqrt(1 + k)


def check(k):
    values = []
    for j in range(-6000, 6001):
        t = math.sqrt(k) * math.exp(j / 400)              # tan x
        values.append(math.cos(math.atan(t)) + math.cos(math.atan(k / t)))
    assert min(values) > 1
    return min(values), max(values)
