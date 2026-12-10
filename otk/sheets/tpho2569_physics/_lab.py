"""Helpers for the TPhO 2569 semiconductor laboratory (source or synthetic readings)."""

from math import log

Q = 1.602e-19
KB = 1.381e-23
T = 298.2

# Multimeter voltage ranges: resolution and accuracy +-(percent of reading + digits x resolution).
RANGES = {"200 mV": (0.1, 0.7, 3), "2000 mV": (1.0, 0.5, 2), "20.00 V": (10.0, 0.7, 3)}  # resolution in mV


def fit(x, y):
    """Unweighted least-squares line with intercept; returns (slope, intercept)."""
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    slope = sxy / sxx
    return slope, my - slope * mx


def ln(values):
    return [log(v) for v in values]


def np_fit(x, y):
    import numpy as np

    slope, intercept = np.polyfit(np.asarray(x, float), np.asarray(y, float), 1)
    return float(slope), float(intercept)
