"""ข้อ 13 — ∠DOC = 60° = ∠AOB, so the arc is 60/360 · 3π = π/2. The answer is the factor of π.

``check`` measures the arc with coordinates; t is the 30."""
from cmath import phase, rect
from math import pi, radians

PARAMS = {'t': 30}
ANSWER = 0.5
TOL = 1e-09
VARIANTS = [{'t': 45}]


def solve(t=30):
    return 3 * 2 * t / 360


def check(t=30):
    a = 1.5 + 0j
    d = -a
    c = rect(1.5, pi + radians(2 * t))                         # the angle at A stands on the arc DC
    assert abs(abs(phase((c - a) / (d - a))) - radians(t)) < 1e-9
    return 1.5 * abs(phase(-c / a)) / pi

