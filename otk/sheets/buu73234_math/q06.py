"""ข้อ 6 — (3/(2√3), −3/2) = (√3/2, −3/2) in polar form: r = √(3/4 + 9/4) = √3, θ = −π/3 (fourth quadrant).

The answer is (r, θ) with θ ∈ (−π, π]. ``check`` searches θ on a grid by converting back, then refines.
"""

import math

PARAMS = {"p": (3 / (2 * math.sqrt(3)), -1.5)}
ANSWER = (math.sqrt(3), -math.pi / 3)
VARIANTS = [{"p": (1.0, 1.0)}, {"p": (-2.0, 0.5)}, {"p": (-1.0, -3.0)}]
TOL = 1e-8


def solve(p=(3 / (2 * math.sqrt(3)), -1.5)):
    x, y = p
    r = math.hypot(x, y)
    theta = math.atan(y / x)
    if x < 0:
        theta += math.pi if y >= 0 else -math.pi
    return (r, theta)


def check(p=(3 / (2 * math.sqrt(3)), -1.5)):
    r = math.hypot(*p)

    def err(t):
        return (r * math.cos(t) - p[0]) ** 2 + (r * math.sin(t) - p[1]) ** 2

    t = min((-math.pi + 2 * math.pi * i / 3600 for i in range(1, 3601)), key=err)
    step = 2 * math.pi / 3600
    for _ in range(80):
        t = min((t - step, t, t + step), key=err)
        step /= 1.5
    return (r, t)
