"""ข้อ 27 — cos θ = (x² + y² − z²)/(2xy) = −1/2: 120°.

``check`` works out the angles for several x and y."""
from math import acos, degrees, sqrt

PARAMS = {'s': 1}                               # x² + s·xy + y²
ANSWER = '2'
VARIANTS = [{'s': 0}, {'s': -1}]


def solve(s=1):
    return {1: '2', 0: '3', -1: '4'}[s]


def check(s=1):
    kinds = set()
    for x, y in ((1, 1), (2, 5), (4, 3)):
        z = sqrt(x * x + s * x * y + y * y)
        a = [degrees(acos(max(-1, min(1, v)))) for v in ((y * y + z * z - x * x) / (2 * y * z), (x * x + z * z - y * y) / (2 * x * z), (x * x + y * y - z * z) / (2 * x * y))]
        kinds.add('4' if any(abs(v - 60) < 1e-6 for v in a) else '3' if abs(max(a) - 90) < 1e-6 else '2' if max(a) > 90 else '1')
    return ', '.join(sorted(kinds))
