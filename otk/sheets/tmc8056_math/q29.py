"""ข้อ 29 — Triangle BED is similar to BCA with the ratio cos B = 20/30, so DE = 36 · 2/3 = 24.

``check`` uses coordinates; ac is the 36."""
from math import hypot, sqrt

PARAMS = {'ac': 36}
ANSWER = 24
VARIANTS = [{'ac': 27}]


def solve(ac=36):
    return ac * 20 / 30


def check(ac=36):
    # B = (0, 0), D = (20, 0), A above D
    h = sqrt(30 * 30 - 20 * 20)
    c = 20 + sqrt(ac * ac - h * h)
    # E is the foot of the perpendicular from C = (c, 0) on BA
    t = c * 20 / (30 * 30)
    return round(hypot(t * 20 - 20, t * h), 9)
