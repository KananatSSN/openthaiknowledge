"""ข้อ 37 — วิธีเซแคนท์สำหรับ f(x) = x³ − x − 3 จาก p₀ = 1.7, p₁ = 1.67: p₂ ≈ 1.671668, p₃ ≈ 1.671700.

The answer is (p₂, p₃) to 6 decimals. ``check`` takes each step as the root of the chord through the last two
points, found with ``numpy.polyfit``.
"""

import numpy as np

PARAMS = {"p0": 1.7, "p1": 1.67}
ANSWER = (1.671668, 1.6717)
VARIANTS = [{"p0": 2.0}, {"p1": 1.5}, {"p0": 1.0, "p1": 2.0}]
TOL = 1e-6


def _f(x):
    return x ** 3 - x - 3


def solve(p0=1.7, p1=1.67):
    ps = [p0, p1]
    for _ in range(2):
        a, b = ps[-2], ps[-1]
        ps.append(b - _f(b) * (b - a) / (_f(b) - _f(a)))
    return (round(ps[2], 6), round(ps[3], 6))


def check(p0=1.7, p1=1.67):
    ps = [p0, p1]
    for _ in range(2):
        a, b = ps[-2], ps[-1]
        slope, intercept = np.polyfit([a, b], [_f(a), _f(b)], 1)
        ps.append(-intercept / slope)
    return (round(float(ps[2]), 6), round(float(ps[3]), 6))
