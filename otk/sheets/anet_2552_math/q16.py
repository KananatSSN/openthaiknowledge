"""ข้อ 16 — z₁ and z₂ are perpendicular with |z₁|² = 9 − 4 = 5, so |z₁ − 2z₂|² = 5 + 16 = 21.

``r``, ``m`` and ``k`` are the 3, |z₂| = 2 and the factor 2. ``check`` builds such numbers."""
import cmath
import math

PARAMS = {'r': 3, 'm': 2, 'k': 2}
ANSWER = 21
VARIANTS = [{'r': 5}, {'k': 3}, {'r': 4, 'm': 1, 'k': -1}]


def solve(r, m, k):
    return r * r - m * m + k * k * m * m


def check(r, m, k):
    w = cmath.rect(m, 0.7)
    lo, hi = 0.0, 100.0
    for _ in range(200):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if abs(cmath.rect(t, 0.7 + math.pi / 2) + w) < r else (lo, t)
    z = cmath.rect(lo, 0.7 + math.pi / 2)
    assert abs(abs(z.conjugate() - w.conjugate()) - r) < 1e-9
    return abs(z - k * w) ** 2
