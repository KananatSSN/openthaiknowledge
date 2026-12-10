"""Sampled angles of the region x ≤ 0, y ≥ 0 under the sphere and above the cone (checks only)."""

import math


def shadow_extremes(a, n=80):
    thetas, radii = [], []
    for i in range(1, n):
        x = -a * i / n
        top = math.sqrt(a * a - x * x)
        for j in range(1, n):
            y = top * j / n
            thetas.append(math.atan2(y, x))
            radii.append(math.hypot(x, y))
    snap = lambda v: round(v / (math.pi / 4)) * math.pi / 4  # noqa: E731
    # the largest radius is reached on the boundary circle: sample it directly
    edge = max(math.hypot(-a * math.cos(t), a * math.sin(t)) for t in (k * math.pi / 400 for k in range(201)))
    return snap(min(thetas)), snap(max(thetas)), edge
