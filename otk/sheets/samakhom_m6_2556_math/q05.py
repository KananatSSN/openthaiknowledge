"""ข้อ 5 — r₂ is (2x + 2y + 1)² + (y + 2)² = 0, only the point (3/2, −2); there log 1 + (−3) = −3 = 3y + 3, so r₂ ⊆ r₁.

``base`` and ``c`` are the 2556 and the last 3. The answer lists the right choices. ``check`` searches quarters for r₂."""
import math
from fractions import Fraction

PARAMS = {'base': 2556, 'c': 3}
ANSWER = (3,)
VARIANTS = [{'c': 1}, {'base': 10}, {'c': 5}]


def solve(base, c):
    return (3,) if Fraction(3, 2) * -2 == 3 * -2 + c else (1,)


def check(base, c):
    in_1 = lambda x, y: 2 * x + y > 0 and abs(math.log(2 * x + y, base) + x * y - 3 * y - c) < 1e-9
    in_2 = lambda x, y: 4 * x * x + 8 * x * y + 5 * y * y + 4 * x + 8 * y + 5 == 0
    G = [Fraction(k, 4) for k in range(-40, 41)]
    r2 = [(x, y) for x in G for y in G if in_2(x, y)]
    # points of r₁ with 2x + y = base: y² + (6 − base)y + 2(c − 1) = 0; at least one is outside r₂
    y = (base - 6 + math.sqrt(max((base - 6) ** 2 - 8 * (c - 1), 0))) / 2
    r1 = [((base - y) / 2, y)]
    choices = (not any(in_1(*p) for p in r2), all(p in r2 for p in r1), all(in_1(*p) for p in r2), all(p[1] > 0 for p in r1 + r2))
    return tuple(i for i, v in enumerate(choices, 1) if v)
