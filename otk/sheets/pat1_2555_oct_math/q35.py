"""ข้อ 35 — 4|z + 1|² = |z + 4|²: 4|z|² + 8x + 4 = |z|² + 8x + 16, |z|² = 4 and |z̄| = 2.

The equation is ``m``|z + 1| = |z + ``m``²|. ``check`` finds a point in several directions."""
import cmath

PARAMS = {'m': 2}
ANSWER = 2
VARIANTS = [{'m': 3}, {'m': 5}, {'m': 1.5}]


def solve(m):
    # (m² − 1)|z|² = m⁴ − m²
    return m


def check(m):
    sizes = []
    for t in (0.3, 1.2, 2.0, 2.9):
        lo, hi = 0.0, 100.0
        f = lambda r: m * abs(cmath.rect(r, t) + 1) - abs(cmath.rect(r, t) + m * m)
        assert f(lo) < 0 < f(hi)
        for _ in range(100):
            r = (lo + hi) / 2
            lo, hi = (r, hi) if f(r) < 0 else (lo, r)
        sizes.append(abs(cmath.rect(lo, t).conjugate()))
    assert max(sizes) - min(sizes) < 1e-9
    return sizes[0]
