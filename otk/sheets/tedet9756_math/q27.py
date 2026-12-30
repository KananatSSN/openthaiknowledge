"""ข้อ 27 — The outline has the sides 1, 1, 1, 1, 2, 2 (times √2) against 3.

``check`` cuts the edges of both solids with the plane; h is the height 4 when the cube has the edge 1."""
from fractions import Fraction
from math import atan2, dist

PARAMS = {'h': 4}
ANSWER = 16
VARIANTS = [{'h': 2}]


def solve(h=4):
    # A to B and on to the edge of the box, twice; two slanted sides; a side on the base for a low box
    return 6 * Fraction(2 * (1 + 1) + 2 * min(2, h - 1) + max(0, 3 - h), 3)


def check(h=4):
    top = h + 1                                  # the plane x + y + z = h + 1, the corner of the box at x = y = 0
    cut = {(x, y, top - x - y) for x in (0, 2) for y in (0, 2) if 0 <= top - x - y <= h}
    cut |= {(x, top - x - z, z) for x in (0, 2) for z in (0, h) if 0 <= top - x - z <= 2}
    cut |= {(top - y - z, y, z) for y in (0, 2) for z in (0, h) if 0 <= top - y - z <= 2}
    mx, my = (sum(p[k] for p in cut) / len(cut) for k in (0, 1))
    ring = sorted(cut, key=lambda p: atan2(p[1] - my, p[0] - mx))
    box = sum(dist(p, q) for p, q in zip(ring, ring[1:] + ring[:1]))
    side = dist((0, 0, top), (1, 0, h))
    assert (1, 0, h) in cut and (0, 1, h) in cut
    return round(6 * (box + side) / (3 * side), 9)

