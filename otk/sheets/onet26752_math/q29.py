"""ข้อ 29 — ∠A = 60°, so AC = 10√3/sin 60° = 20.

``check`` uses Pythagoras with AB = AC/2; k is the 10."""
from math import asin, cos, sqrt

PARAMS = {'k': 10}
ANSWER = 20
TOL = 1e-09
VARIANTS = [{'k': 8}]


def solve(k=10):
    return 2 * k


def check(k=10):
    ac = sqrt(3 * k * k / (1 - 0.25))
    assert abs(cos(asin(k * sqrt(3) / ac)) - 0.5) < 1e-9
    return ac

