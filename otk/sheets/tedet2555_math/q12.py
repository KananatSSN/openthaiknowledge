"""ข้อ 12 — The arrow is a triangle of 9 and a rectangle of 8.

``check`` counts small cells; a is the 2 of the tail (E and F at −2)."""
PARAMS = {'a': 2}
ANSWER = 17
VARIANTS = [{'a': 4}]


def solve(a=2):
    p = ((2, 5), (5, 2), (2, -1), (2, 1), (-a, 1), (-a, 3), (2, 3))
    return abs(sum(p[k - 1][0] * p[k][1] - p[k][0] * p[k - 1][1] for k in range(7))) / 2


def check(a=2):
    n = 60                                       # strips across each unit
    area = 0.0
    for k in range(-a * n, 5 * n):
        x = (k + 0.5) / n
        area += (2 if x < 2 else (7 - x) - (x - 3)) / n
    return round(area, 6)

