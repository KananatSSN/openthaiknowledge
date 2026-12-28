"""ข้อ 91 — ∠ADC = 50°, so the opposite angle ABC is 130°.

``check`` measures on a unit circle."""
import math

PARAMS = {'aoc': 100}
ANSWER = 130
VARIANTS = [{'aoc': 80}, {'aoc': 130}, {'aoc': 64}]


def solve(aoc=100):
    return 180 - aoc / 2


def check(aoc=100):
    A, B, C = [(math.cos(math.radians(t)), math.sin(math.radians(t))) for t in (0, 0.4 * aoc, aoc)]
    u, v = (A[0] - B[0], A[1] - B[1]), (C[0] - B[0], C[1] - B[1])
    return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v)))
