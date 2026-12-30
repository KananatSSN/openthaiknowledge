"""ข้อ 6 — BFDE is a parallelogram with the base 11 − 5 = 6 and the height 6: 36.

``check`` uses the formula with coordinates; ad is the 11."""
PARAMS = {'ad': 11}
ANSWER = 36
VARIANTS = [{'ad': 12}]


def solve(ad=11):
    return (ad - 5) * 6


def check(ad=11):
    pts = [(0, 0), (ad - 5, 0), (ad, 6), (5, 6)]                    # B, F, D, E
    return abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(pts, pts[1:] + pts[:1]))) / 2

