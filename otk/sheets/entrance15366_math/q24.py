"""ข้อ 24 — 4u · v = 25 − 16 and |v|² = 20, so cos θ = (9/4)/√10 ≈ 0.7115, just above cos 45°.

``check`` finds the angle from triangles with these sides."""
from math import acos, cos, pi, sqrt

PARAMS = {'s': 5, 'd': 4}
ANSWER = '2'
VARIANTS = [{'s': 4.6}, {'d': 5}]
_I = ((0, 30), (30, 45), (45, 60), (60, 90))


def _pick(deg):
    return ', '.join(str(i) for i, (a, b) in enumerate(_I, 1) if a < deg < b) or 'ไม่มี'


def solve(s=5, d=4):
    v2 = (s * s + d * d) / 2 - 0.5
    return _pick(acos((s * s - d * d) / 4 / sqrt(0.5 * v2)) * 180 / pi)


def check(s=5, d=4):
    # halve on θ, with |v| fixed by the sum of squares of the two diagonals
    v = sqrt((s * s + d * d) / 2 - 0.5)
    lo, hi = 0.0, pi
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if sqrt(0.5 + v * v + 2 * sqrt(0.5) * v * cos(t)) > s else (lo, t)
    return _pick(round(lo * 180 / pi, 9))
