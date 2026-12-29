"""ข้อ 59 — the greatest rectangle is half the triangle, whether it stands on a leg or on the longest side.

``check`` slides the corner along in both positions."""
PARAMS = {'legs': (3, 4)}
ANSWER = 3
TOL = 1e-6
VARIANTS = [{'legs': (6, 8)}, {'legs': (5, 12)}]


def solve(legs=(3, 4)):
    return legs[0] * legs[1] / 4


def check(legs=(3, 4)):
    a, b = legs
    c = (a * a + b * b) ** 0.5
    h, n = a * b / c, 2000
    corner = max(a * t * b * (1 - t) for t in (k / n for k in range(n + 1)))
    side = max(c * (1 - t) * h * t for t in (k / n for k in range(n + 1)))
    return max(corner, side)
