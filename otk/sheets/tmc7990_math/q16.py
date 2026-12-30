"""ข้อ 16 — I is the middle of CD: BCI is 1/4 and BTM is 1/5 of ABM = 1/4, that is 1/20, so ITMC = 1/5.

``check`` uses coordinates and the shoelace formula; s is the area of the square."""
PARAMS = {'s': 1}
ANSWER = 1 / 5
VARIANTS = [{'s': 4}]


def solve(s=1):
    return s * (1 / 4 - 1 / 20)


def check(s=1):
    # A = (0, 0), B = (1, 0), M = (1, 1/2); BT ⊥ AM
    t = (1 * 1) / (1 + 0.25)
    T = (t, t / 2)
    dx, dy = T[0] - 1, T[1]
    pts = [(1 + dx / dy, 1.0), T, (1, 0.5), (1, 1)]
    return s * abs(sum(p * w - q * r for (p, q), (r, w) in zip(pts, pts[1:] + pts[:1]))) / 2
