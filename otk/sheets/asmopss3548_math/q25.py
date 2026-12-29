"""ข้อ 25 — 4 scents with C(6, 2) pairs of colours: 60/276 = 0.22.

``check`` lists the pairs of boxes."""
from math import comb

PARAMS = {'colours': 6}
ANSWER = 0.22
VARIANTS = [{'colours': 3}]


def solve(colours=6):
    return round(4 * comb(colours, 2) / comb(4 * colours, 2), 2)


def check(colours=6):
    boxes = [(c, s) for c in range(colours) for s in range(4)]
    pairs = [(p, q) for i, p in enumerate(boxes) for q in boxes[i + 1:]]
    return round(sum(p[0] != q[0] and p[1] == q[1] for p, q in pairs) / len(pairs), 2)
