"""ข้อ 19 — (√3, −3, 2) in spherical coordinates: ρ = √(3 + 9 + 4) = 4, θ = 2π − π/3 = 5π/3, φ = arccos(2/4) = π/3.

The answer is (ρ, θ, φ) with θ ∈ [0, 2π). ``solve`` uses arctan and quadrant rules; ``check`` searches (θ, φ) by converting back
to Cartesian on a grid and refining (no inverse trig).
"""

import math

PARAMS = {"p": (math.sqrt(3), -3.0, 2.0)}
ANSWER = (4.0, 5 * math.pi / 3, math.pi / 3)
VARIANTS = [{"p": (1.0, 1.0, 1.0)}, {"p": (-2.0, 0.5, -1.0)}, {"p": (0.0, 3.0, 4.0)}]
TOL = 1e-7


def solve(p=(math.sqrt(3), -3.0, 2.0)):
    x, y, z = p
    rho = math.sqrt(x * x + y * y + z * z)
    theta = math.atan(y / x) if x else math.pi / 2 * (1 if y > 0 else 3)
    if x < 0:
        theta += math.pi
    theta %= 2 * math.pi
    return (rho, theta, math.acos(z / rho))


def check(p=(math.sqrt(3), -3.0, 2.0)):
    rho = math.dist((0, 0, 0), p)

    def err(t, f):
        return (rho * math.sin(f) * math.cos(t) - p[0]) ** 2 + (rho * math.sin(f) * math.sin(t) - p[1]) ** 2 + (rho * math.cos(f) - p[2]) ** 2

    best = min(((err(2 * math.pi * i / 720, math.pi * j / 360), i, j) for i in range(720) for j in range(361)))
    t, f = 2 * math.pi * best[1] / 720, math.pi * best[2] / 360
    step = math.pi / 360
    for _ in range(60):
        cands = [(err(t + dt, f + df), t + dt, f + df) for dt in (-step, 0, step) for df in (-step, 0, step)]
        _, t, f = min(cands)
        step /= 1.5
    return (rho, t % (2 * math.pi), f)
