"""A parametric curve x = p t² + q, y = t + r (a sketch item) is the parabola x = p(y − r)² + q opening along x, vertex (q, r).
``features`` reads it off; ``features_numeric`` samples t and fits x as a quadratic in y (numpy)."""

import numpy as np


def features(p, q, r, s=1.0):
    """y = s t + r in general: x = (p/s²)(y − r)² + q."""
    return ((q, r), p / s ** 2)


def features_numeric(p, q, r, s=1.0):
    ts = np.linspace(-2, 2, 9)
    xs, ys = p * ts ** 2 + q, s * ts + r
    a, b, c = np.polyfit(ys, xs, 2)
    yv = -b / (2 * a)
    return ((float(np.polyval([a, b, c], yv)), float(yv)), float(a))
