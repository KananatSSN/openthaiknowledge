"""ข้อ 2 — y = 2x + 4 and y = −x/2 meet at (−8/5, 4/5); base 2.

``check`` finds the meeting point by halving and uses the shoelace formula."""
PARAMS = {'q': (-1, 2)}
ANSWER = 0.8
VARIANTS = [{'q': (-1, 1)}, {'q': (-1, 3)}]


def solve(q=(-1, 2)):
    m = q[1] / (q[0] + 2)
    return 2 * m / (m * m + 1)


def check(q=(-1, 2)):
    m = q[1] / (q[0] + 2)
    lo, hi = -2.0, 0.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if m * (x + 2) < -x / m else (lo, x)
    pts = ((-2, 0), (0, 0), (lo, -lo / m))
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))) / 2
