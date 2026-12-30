"""ข้อ 9 — The parts have the bases 4 and 8 and the height 4.

``check`` compares the two ways the parts lie; h is CD = 8."""
from fractions import Fraction

PARAMS = {'h': 8}
ANSWER = 96
VARIANTS = [{'h': 12}]


def solve(h=8):
    s = Fraction(h, 2)                           # height of a part, also its short base
    return 4 * (s + 2 * s) * s / 2


def check(h=8):
    # a part has the bases p < q and the height t
    out = set()
    for p in range(1, 40):
        for r in range(p + 1, 60):
            t = Fraction(h, 2)                   # two parts lie above each other
            # the right part has CD as its long base and stands t wide; below lie two parts side by side
            if r == h and p + t == r and r + p == 2 * p + t:
                top, bottom = p + t, r + r
                assert (top + bottom) * h / 2 == 4 * (p + r) * t / 2
                out.add((top + bottom) * h / 2)
    return out.pop() if len(out) == 1 else None

