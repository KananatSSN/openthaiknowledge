"""ข้อ 24 — sec²x − 2 = tan²x − 1 = (tan x − 1)(tan x + 1), so the limit is 2.

``check`` evaluates close to the point; k is the tangent there."""
from math import atan, cos, tan

PARAMS = {'k': 1}
ANSWER = 2
VARIANTS = [{'k': 2}]
TOL = 1e-4


def solve(k=1):
    return 2 * k


def check(k=1):
    values = [(1 / cos(x) ** 2 - 1 - k * k) / (tan(x) - k) for x in (atan(k) - 1e-5, atan(k) + 1e-5)]
    return sum(values) / 2
