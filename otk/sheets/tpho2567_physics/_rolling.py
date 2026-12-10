"""Helpers for the TPhO 2567 rolling-friction laboratory (synthetic or source readings)."""

from math import radians, sin, sqrt

GRAVITY = 9.78  # Phitsanulok, as the source gives


def mean(values):
    return sum(values) / len(values)


def fit(x, y):
    """Unweighted least-squares line y = slope*x + intercept."""
    xm, ym = mean(x), mean(y)
    slope = sum((a - xm) * (b - ym) for a, b in zip(x, y)) / sum((a - xm) ** 2 for a in x)
    return slope, ym - slope * xm


def accelerations(times, distance_cm):
    return [2 * distance_cm / 100 / t**2 for t in times]


def rail_factor(radius_cm, spacing_cm):
    """k = R / sqrt(R^2 - L^2/4)."""
    return radius_cm / sqrt(radius_cm**2 - spacing_cm**2 / 4)


def sines(angles_deg):
    return [sin(radians(a)) for a in angles_deg]
