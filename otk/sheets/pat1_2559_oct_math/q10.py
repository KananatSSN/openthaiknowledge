"""ข้อ 10 — squaring, 2|z|² − 6(x − y) + 9 = |z|² − 6(x − y) + 18, so x² + y² = 9.

The 3 is ``k``. ``check`` finds the point of the curve along many directions and confirms |z|² never changes."""
import cmath

PARAMS = {'k': 3}
ANSWER = 9
VARIANTS = [{'k': 2}, {'k': 5}, {'k': 0.5}]


def solve(k):
    return 2 * k * k - k * k


def check(k):
    seen = []
    for j in range(12):
        u = cmath.exp(1j * (0.1 + j * 0.5))
        gap = lambda r: abs((1 + 1j) * r * u - k) - abs(k * (1 - 1j) - r * u)
        lo, hi = 0.0, 100.0
        assert gap(lo) < 0 < gap(hi)
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if gap(m) < 0 else (lo, m)
        seen.append(lo * lo)
    assert max(seen) - min(seen) < 1e-9
    return seen[0]
