"""ข้อ 23 — AO·AC = 9²/2 and AO·AB = 5²/2, so AO·BC = (81 − 25)/2 = 28.

``ac`` and ``ab`` are the 9 and 5. ``check`` works out O for triangles with several angles at A."""
import math
from fractions import Fraction

PARAMS = {'ac': 9, 'ab': 5}
ANSWER = 28
VARIANTS = [{'ac': 5}, {'ab': 8}, {'ac': 4, 'ab': 7}]


def solve(ac, ab):
    return Fraction(ac * ac - ab * ab, 2)


def check(ac, ab):
    out = []
    for deg in (35, 90, 128):
        t = math.radians(deg)
        B, C = (ab, 0.0), (ac * math.cos(t), ac * math.sin(t))
        # O is as far from A = (0, 0) as from B and from C
        x = ab / 2
        y = (ac * ac / 2 - C[0] * x) / C[1]
        assert abs(math.dist((x, y), B) - math.hypot(x, y)) < 1e-9 and abs(math.dist((x, y), C) - math.hypot(x, y)) < 1e-9
        out.append(x * (C[0] - B[0]) + y * (C[1] - B[1]))
    return out[0] if max(out) - min(out) < 1e-9 else None
