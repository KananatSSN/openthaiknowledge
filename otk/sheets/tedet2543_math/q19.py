"""ข้อ 19 — (2t + 1) + (3s + 1) = 120 and t + s = 50.

``check`` tries the numbers of triangles; m is the 120 matches."""
PARAMS = {'m': 120}
ANSWER = 32
VARIANTS = [{'m': 125}]


def solve(m=120):
    return 3 * 50 + 2 - m


def check(m=120):
    for t in range(1, 50):
        triangles = 3 + 2 * (t - 1)
        squares = 4 + 3 * (50 - t - 1)
        if triangles + squares == m:
            return t
    return None

