"""ข้อ 14 — 2c² − 3c + 1 = 0 gives cos 2x = 1 or 1/2; on 0 ≤ x < π/2 the solutions are 0 and π/6.

With the printed range, 0 ≤ x < 2π, there are six solutions and they add to 5π, which is not an option.
``check`` tests twelfths of π in the equation."""
from math import cos, pi, sin

PARAMS = {'end': 0.5}                           # the range ends at end · π
ANSWER = 0.5235987755982988
VARIANTS = [{'end': 2}, {'end': 1}]


def solve(end=0.5):
    # in each full turn of 2x: 0, π/6 and π − π/6
    if end == 0.5:
        return pi / 6
    return sum(3 * k * pi + pi for k in range(end))


def check(end=0.5):
    xs = [k * pi / 12 for k in range(round(12 * end))]
    return sum(x for x in xs if abs(2 * sin(2 * x) ** 2 + 3 * cos(2 * x) - 3) < 1e-9)
