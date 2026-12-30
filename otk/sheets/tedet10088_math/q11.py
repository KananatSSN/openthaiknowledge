"""ข้อ 11 — BC · DE = AB · CD = 256, and the area is half of it.

``check`` computes for several lengths of BC; c is the 32."""
from fractions import Fraction

PARAMS = {'c': 32}
ANSWER = 128
VARIANTS = [{'c': 25}]


def solve(c=32):
    return 4 * c


def check(c=32):
    out = set()
    for b in (1, 5, 16):
        de = Fraction(8 * c, b)
        # B = (0, 0), C = (b, 0), E = (b + c, -de)
        out.add(b * de / 2)
    return out.pop() if len(out) == 1 else None

