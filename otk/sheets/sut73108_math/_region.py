"""Angle ranges of a ball segment, found by sampling points (checks only)."""

import math


def sampled_angles(radius, keep, count=24):
    """(φ min, φ max, θ min, θ max) over sample points of the ball that satisfy keep(x, y, z).

    θ is measured in [−π/2, 3π/2) so that the half-spaces used on the sheets stay
    contiguous, and each extreme is rounded to the nearest multiple of π/4.
    """
    phis, thetas = [], []
    step = 2 * radius / count
    for i in range(count + 1):
        for j in range(count + 1):
            for k in range(count + 1):
                x, y, z = -radius + i * step, -radius + j * step, -radius + k * step
                r = math.sqrt(x * x + y * y + z * z)
                if r == 0 or r > radius or not keep(x, y, z):
                    continue
                phis.append(math.acos(z / r))
                if x or y:
                    t = math.atan2(y, x)
                    thetas.append(t + 2 * math.pi if t < -math.pi / 2 else t)
    snap = lambda v: round(v / (math.pi / 4)) * math.pi / 4  # noqa: E731
    return snap(min(phis)), snap(max(phis)), snap(min(thetas)), snap(max(thetas))
