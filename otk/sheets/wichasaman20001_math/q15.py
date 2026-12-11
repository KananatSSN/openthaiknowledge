"""ข้อ 15 — the figure: A bottom left with ∠BAD = 90°, B above A, D to the right, C above between them. In triangle ABC,
49 = AB² + 25 + 5AB gives AB = 3, and cos BAC = (9 + 49 − 25)/42 = 11/14. ∠CAD = 90° − ∠BAC, so
sin CAD = 11/14 and the area of ACD is ½ · 7 · 8 · 11/14 = 22.

The answer is the area of ACD. ``check`` places A = (0, 0), B = (0, AB), D = (AD, 0), finds C from B by
the 120° turn, and uses the shoelace formula."""

import math

PARAMS = {'bc': 5, 'ac': 7, 'ad': 8, 'angle_b': 120}
ANSWER = 22
VARIANTS = [{'ad': 10}, {'bc': 3, 'ac': 7}, {'bc': 8, 'ac': 13, 'ad': 6}]


def solve(bc=5, ac=7, ad=8, angle_b=120):
    cb = math.cos(math.radians(angle_b))
    # ab² − 2·ab·bc·cos B + bc² − ac² = 0
    ab = (2 * bc * cb + math.sqrt(4 * bc * bc * cb * cb - 4 * (bc * bc - ac * ac))) / 2
    cos_bac = (ab * ab + ac * ac - bc * bc) / (2 * ab * ac)
    return 0.5 * ac * ad * cos_bac                    # sin(90° − BAC) = cos BAC


def check(bc=5, ac=7, ad=8, angle_b=120):
    lo, hi = 1e-9, 100.0                              # find AB so that |AC| = ac
    def C_of(ab):
        # at B = (0, ab) the side BA points down; turn by angle_b toward +x
        t = math.radians(-90 + angle_b)
        return (bc * math.cos(t), ab + bc * math.sin(t))
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if math.hypot(*C_of(mid)) < ac else (lo, mid)
    C = C_of(lo)
    pts = [(0, 0), C, (ad, 0)]
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]))) / 2
