"""Least-squares helpers for explicitly synthetic laboratory readings."""

from math import pi


def fit(x, y):
    xm = sum(x) / len(x)
    ym = sum(y) / len(y)
    slope = sum((a - xm) * (b - ym) for a, b in zip(x, y)) / sum((a - xm) ** 2 for a in x)
    return slope, ym - slope * xm


def normal_data(lengths, readings, cycles):
    x = [1 / length for length in lengths]
    y = [(2 * pi * cycles / (sum(row) / len(row))) ** 2 for row in readings]
    return x, y
