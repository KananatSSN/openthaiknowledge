"""ข้อ 153 — |4i + 9|z|²| = 6√2|z| gives (9|z|² − 4)² = 0, so |z| = 2/3, in (1/2, 1].

``check`` minimises |4i/z + 9z̄| over |z| for several arguments and reads off where it equals the given value; k is the 4."""
from math import cos, sin, sqrt

PARAMS = {'k': 4}
ANSWER = 2 / 3
VARIANTS = [{'k': 9}]
TOL = 1e-6


def solve(k=4):
    # 6√2 becomes √(18k), so that the square stays complete
    return sqrt(k) / 3


def check(k=4):
    radii = set()
    for t in (0.3, 1.7, 4.0):
        unit = complex(cos(t), sin(t))

        def size(r):
            z = r * unit
            return abs(k * 1j / z + 9 * z.conjugate())
        lo, hi = 0.01, 10.0
        for _ in range(200):
            a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            lo, hi = (lo, b) if size(a) < size(b) else (a, hi)
        assert abs(size(lo) - sqrt(18 * k)) < 1e-9
        radii.add(round(lo, 6))
    assert max(radii) - min(radii) < 1e-5
    return sum(radii) / len(radii)
