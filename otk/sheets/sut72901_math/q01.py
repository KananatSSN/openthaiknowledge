"""ข้อ 1 — d/dx sec⁻¹x = 1/(|x|√(x² − 1)); at x₀ = √2: 1/√2. ``check`` inverts sec by bisection and differentiates."""

import math

PARAMS = {"x0": math.sqrt(2)}
ANSWER = 1 / math.sqrt(2)
VARIANTS = [{"x0": 2.0}, {"x0": 1.5}, {"x0": 3.0}]
TOL = 1e-6


def solve(x0=math.sqrt(2)):
    return 1 / (abs(x0) * math.sqrt(x0 * x0 - 1))


def _arcsec(x):
    lo, hi = 0.0, math.pi / 2 - 1e-15
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if 1 / math.cos(mid) < x else (lo, mid)
    return (lo + hi) / 2


def check(x0=math.sqrt(2)):
    h = 1e-6
    return (_arcsec(x0 + h) - _arcsec(x0 - h)) / (2 * h)
