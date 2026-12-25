"""ข้อ 3 — with u = log x and v = log y the value is (1/u + 1/v)(u + v) = 2 + u/v + v/u ≥ 4.

``k`` = 1 is a factor on the second logarithm; the 2559 cancels. ``check`` tries many x and y."""
import math

PARAMS = {'k': 1}
ANSWER = 4
TOL = 1e-6
VARIANTS = [{'k': 4}, {'k': 2}, {'k': 9}]


def solve(k):
    return (1 + math.sqrt(k)) ** 2


def check(k):
    log = lambda base: math.log(2559) / math.log(base)
    y = 3.0
    return min((log(x) + k * log(y)) / log(x * y) for x in (y ** (j / 2000) for j in range(100, 8001)))
