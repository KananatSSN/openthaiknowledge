"""ข้อ 26 — With the depth 2 and zones of length 1 the water fills 8/9 of 9/2 units after 80 minutes.

``check`` fills the pool in thin layers; t is the 80 minutes."""
from fractions import Fraction

PARAMS = {'t': 80}
ANSWER = 325
VARIANTS = [{'t': 160}]


def solve(t=80):
    low = Fraction(2, 3) + Fraction(2, 3) ** 2 / 2
    full = 1 + Fraction(3, 2) + 2
    return t * (full / low - 1)


def check(t=80):
    n = 30000
    layer = []
    for k in range(n):
        z = (k + 0.5) * 2 / n                    # height above the deep floor
        layer.append(1 + z if z < 1 else 3)
    return round(t * (sum(layer) / sum(layer[:n // 3]) - 1), 2)

