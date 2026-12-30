"""ข้อ 9 — From (4, −8) to (12, 58) minute 8 is the middle: (−8 + 58)/2 = 25.

``check`` goes along the graph in quarter minutes; t is the 8."""
PARAMS = {'t': 8}
ANSWER = 25
TOL = 1e-09
VARIANTS = [{'t': 10}]


def solve(t=8):
    return -8 + 66 * (t - 4) / 8


def check(t=8):
    pts = [(0, -20), (2, -8), (4, -8), (12, 58), (17, 58), (20, 64)]
    x, y = 0, -20
    while x < t:
        (a, b), (c, d) = next((p, r) for p, r in zip(pts, pts[1:]) if p[0] <= x < r[0])
        x, y = x + 0.25, y + 0.25 * (d - b) / (c - a)
    return y

