"""ข้อ 6 — x² = ½, arccos ½ = 60° and sin(12° + 60°) = sin 72° ≈ 0.951, in (√3/2, 1): choice 4.

π/15 is ``deg`` = 12°. The answer is the number of the interval (None for no interval). ``check`` compares squares."""
import math

PARAMS = {'deg': 12}
ANSWER = 4
VARIANTS = [{'deg': -20}, {'deg': -40}, {'deg': -10}]


def solve(deg):
    t = deg + 60
    # sin 30°, 45°, 60°, 90°
    return next((i for i, (a, b) in enumerate(((0, 30), (30, 45), (45, 60), (60, 90)), 1) if a < t < b), None)


def check(deg):
    x = math.sin(math.pi / 4)
    v = math.sin(math.radians(deg) + math.acos(x * x))
    return next((i for i, (a, b) in enumerate(((0, 1), (1, 2), (2, 3), (3, 4)), 1) if v > 0 and a < 4 * v * v < b), None)
