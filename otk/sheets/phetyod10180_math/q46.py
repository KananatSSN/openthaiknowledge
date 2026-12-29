"""ข้อ 46 — m = 1/(1 + 1) = 1/2 and n = ln 1 = 0, so n³ + m³ = 1/8.

``check`` evaluates close to 0; k multiplies tan A."""
from math import log, sin, tan

PARAMS = {'k': 1}
ANSWER = 1 / 8
VARIANTS = [{'k': 2}]
TOL = 1e-4


def solve(k=1):
    return (1 / (1 + k)) ** 3


def check(k=1):
    A = 1e-4
    return (sin(A) / (A + k * tan(A))) ** 3 + (log(sin(A)) - log(A)) ** 3
