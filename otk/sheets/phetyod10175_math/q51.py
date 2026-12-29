"""ข้อ 51 — w − 4i = −(9 + 6iz)/(z − 2i); on |z|² = 3 its size is 6√(3/4) = 3√3, so the value is 9.

``check`` takes several z; m is the number under the outer root."""
from math import cos, sin, sqrt

PARAMS = {'m': 3}
ANSWER = 9
VARIANTS = [{'m': 12}]


def solve(m=3):
    return sqrt(m) * 6 * sqrt(3 / 4)


def check(m=3):
    values = []
    for k in range(12):
        z = sqrt(3) * complex(cos(k / 2), sin(k / 2))
        w = -(1 + 2j * z) / (z - 2j)
        assert abs(z * w + 2j * z - 2j * w + 1) < 1e-9
        values.append(sqrt(m) * abs(w - 4j))
    assert max(values) - min(values) < 1e-9
    return values[0]
