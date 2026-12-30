"""ข้อ 17 — AB² = AD · AC, so ABD and ACB are similar with the ratio 1 : 2.

``check`` computes with the law of cosines; s is the 240."""
from math import sqrt

PARAMS = {'s': 240}
ANSWER = 120
VARIANTS = [{'s': 180}]


def solve(s=240):
    return s // 2


def check(s=240):
    out = set()
    for d in (0.35, 0.4, 0.45):              # AD as a part of BC
        d *= s
        ab, ac = 2 * d, 4 * d
        cos_a = (ab * ab + ac * ac - s * s) / (2 * ab * ac)
        out.add(round(sqrt(ab * ab + d * d - 2 * ab * d * cos_a), 6))
    return out.pop() if len(out) == 1 else None

