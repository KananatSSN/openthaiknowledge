"""ข้อ 18 — 4 is between π and 3π/2, where both are negative. π/4 has x = y; sin θ = cos θ at two angles; arccos runs from 0 to π; cos(2 cos⁻¹ θ) = 2θ² − 1.

``check`` works out the numbers."""
from math import acos, cos, pi, sin

PARAMS = {'arc': 4}
ANSWER = '3'
VARIANTS = [{'arc': 5}]


def solve(arc=4):
    return '3' if pi < arc < 3 * pi / 2 or 0 < arc < pi / 2 else 'ไม่มี'


def check(arc=4):
    one = abs(cos(pi / 4) - sin(pi / 4)) > 1e-9
    d = [sin(k * pi / 180) - cos(k * pi / 180) for k in range(361)]
    two = sum(abs(v) < 1e-9 for v in d) == 1
    four = all(-pi / 2 <= acos(x) <= pi / 2 for x in (-1, -0.5, 0, 1))
    five = all(abs(cos(2 * acos(t)) - 1 + t * t / 2) < 1e-9 for t in (-1, -0.3, 0.5))
    return ', '.join(str(i) for i, v in enumerate((one, two, sin(arc) * cos(arc) > 0, four, five), 1) if v) or 'ไม่มี'
