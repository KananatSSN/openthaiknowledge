"""ข้อ 2 — ขอบเขตของ θ ของบริเวณในข้อ 1.

x runs over [−R, R] and 0 ≤ y ≤ √(R² − x²): the half-space y ≥ 0, so 0 ≤ θ ≤ π.
Parameterised by the half-space kept (y ≥ 0, x ≤ 0 or x ≥ 0), the answer is the θ range
(in [−π/2, 3π/2)): (0, π). ``check`` samples points of the region.
"""

import math

from ._region import sampled_angles

HALVES = {"y>=0": (0.0, math.pi), "x<=0": (math.pi / 2, 3 * math.pi / 2), "x>=0": (-math.pi / 2, math.pi / 2)}
# Strict tests keep the boundary plane x = 0 (θ = ±π/2) out of the sample.
TESTS = {"y>=0": lambda x, y: y >= 0, "x<=0": lambda x, y: x < 0, "x>=0": lambda x, y: x > 0}
PARAMS = {"R": 2.0, "half": "y>=0"}
ANSWER = (0.0, math.pi)
VARIANTS = [{"R": 1.0}, {"half": "x<=0"}, {"half": "x>=0", "R": 3.0}]


def solve(R=2.0, half="y>=0"):
    return HALVES[half]


def check(R=2.0, half="y>=0"):
    return sampled_angles(R, lambda x, y, z: z >= 0 and TESTS[half](x, y))[2:]
