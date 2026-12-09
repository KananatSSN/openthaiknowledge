"""ข้อ 30 — of (10, 15, 4), (6, 6, 6), (7, 7, 3) and (9, 40, 41), only 10, 15, 4 fails the triangle inequality (10 + 4 < 15): option 1.

The answer is the option that is not a triangle. ``check`` tries to build each triangle with the law of cosines."""

PARAMS = {'options': ((10, 15, 4), (6, 6, 6), (7, 7, 3), (9, 40, 41))}
ANSWER = 1
VARIANTS = [{'options': ((3, 4, 5), (1, 1, 3), (7, 7, 3), (9, 40, 41))}, {'options': ((3, 4, 5), (6, 6, 6), (7, 7, 3), (9, 40, 50))}, {'options': ((3, 4, 5), (6, 6, 6), (1, 2, 3), (9, 40, 41))}]


def solve(options=((10, 15, 4), (6, 6, 6), (7, 7, 3), (9, 40, 41))):
    bad = [i + 1 for i, (a, b, c) in enumerate(options) if 2 * max(a, b, c) >= a + b + c]
    return bad[0] if len(bad) == 1 else None


def check(options=((10, 15, 4), (6, 6, 6), (7, 7, 3), (9, 40, 41))):
    bad = []
    for i, (a, b, c) in enumerate(options):
        cosC = (a * a + b * b - c * c) / (2 * a * b)
        cosA = (b * b + c * c - a * a) / (2 * b * c)
        if not (-1 < cosC < 1 and -1 < cosA < 1):
            bad.append(i + 1)
    return bad[0] if len(bad) == 1 else None
